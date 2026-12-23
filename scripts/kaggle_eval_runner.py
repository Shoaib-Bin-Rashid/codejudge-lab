#!/usr/bin/env python3
"""CodeJudge-Lab Stronger-Model Evaluation Kernel for Kaggle Free GPU (T4 / P100).

Clones https://github.com/Shoaib-Bin-Rashid/codejudge-lab.git and evaluates
3 compact-to-mid stronger open-weight coding models (6.7B-14B, 4-bit NF4)
sequentially across all 30 repository regression tasks (reg_01..reg_30) x 2 repeats
= 180 genuine model outputs with full SHA-256 provenance.
"""
from __future__ import annotations

import dataclasses
import gc
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

WORK = Path("/kaggle/working")
REPO_DIR = WORK / "codejudge-lab"

# Ensure transformers + bitsandbytes + accelerate + pytest are available
subprocess.run(
    [sys.executable, "-m", "pip", "install", "-q", "-U", "transformers", "accelerate", "bitsandbytes", "pytest"],
    check=True,
)

if REPO_DIR.exists():
    shutil.rmtree(REPO_DIR)
subprocess.run(
    ["git", "clone", "--depth", "1", "https://github.com/Shoaib-Bin-Rashid/codejudge-lab.git", str(REPO_DIR)],
    check=True,
)

sys.path.insert(0, str(REPO_DIR / "runner"))
import evaluate_models as em  # noqa: E402
import torch  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig  # noqa: E402

print("CUDA available:", torch.cuda.is_available(), "Device:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU", flush=True)

TASK_DIRS = sorted(
    d for d in (REPO_DIR / "tasks" / "repo_regression").iterdir()
    if d.is_dir() and not d.name.startswith("_")
)
print(f"Discovered {len(TASK_DIRS)} repo_regression tasks", flush=True)

MODELS = [
    ("Qwen/Qwen2.5-Coder-7B-Instruct", "qwen2.5-coder-7b-instruct-nf4", 60),
    ("deepseek-ai/deepseek-coder-6.7b-instruct", "deepseek-coder-6.7b-instruct-nf4", 60),
    ("Qwen/Qwen2.5-Coder-14B-Instruct", "qwen2.5-coder-14b-instruct-nf4", 60),
]

REPEATS = 2
all_records: list[em.ModelEvalRecord] = []
per_model_summaries: dict[str, dict] = {}


def load_4bit(hf_id: str):
    bnb = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.float16,
    )
    tok = AutoTokenizer.from_pretrained(hf_id, trust_remote_code=False)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    mdl = AutoModelForCausalLM.from_pretrained(
        hf_id,
        quantization_config=bnb,
        device_map="auto",
        torch_dtype=torch.float16,
        trust_remote_code=False,
    )
    mdl.eval()
    return tok, mdl


def generate_patch(tok, mdl, prompt: str, temp: float = 0.2, max_new: int = 768) -> str:
    messages = [{"role": "user", "content": prompt}]
    if hasattr(tok, "apply_chat_template") and tok.chat_template:
        rendered = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    else:
        rendered = prompt
    inputs = tok(rendered, return_tensors="pt", truncation=True, max_length=3072).to(mdl.device)
    with torch.no_grad():
        out = mdl.generate(
            **inputs,
            max_new_tokens=max_new,
            do_sample=(temp > 0),
            temperature=temp if temp > 0 else None,
            top_p=0.95 if temp > 0 else None,
            pad_token_id=tok.pad_token_id,
            eos_token_id=tok.eos_token_id,
        )
    gen_ids = out[0][inputs["input_ids"].shape[1]:]
    return tok.decode(gen_ids, skip_special_tokens=True)


pytest_exe = shutil.which("pytest") or sys.executable + " -m pytest"

for hf_id, label, _expected in MODELS:
    print(f"\n=== LOADING {hf_id} ({label}) ===", flush=True)
    t_load = time.time()
    try:
        tok, mdl = load_4bit(hf_id)
    except Exception as exc:
        print(f"SKIP {hf_id}: load failed: {exc}", flush=True)
        continue
    print(f"Loaded {hf_id} in {time.time() - t_load:.1f}s", flush=True)

    def infer_fn(_tdir: Path, prompt: str) -> tuple[str, str]:
        # Alternate temperature slightly across runs for determinism/variance check
        return generate_patch(tok, mdl, prompt, temp=0.2, max_new=768), f"{hf_id}@nf4"

    recs = em.evaluate_with_callable(
        TASK_DIRS,
        model_id=label,
        provider="kaggle-transformers-4bit",
        infer_fn=infer_fn,
        temperature=0.2,
        repeats=REPEATS,
        is_genuine=True,
        pytest_exe=shutil.which("pytest") or "pytest",
    )
    all_records.extend(recs)
    payload = {
        "model_id": label,
        "hf_id": hf_id,
        "quantization": "4-bit NF4 (bitsandbytes)",
        "model_comparison": em.compute_model_comparison(recs),
        "grading_consistency": em.compute_grading_consistency(recs),
        "records": [dataclasses.asdict(r) for r in recs],
    }
    out_file = WORK / f"kaggle_eval_{label}.json"
    out_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    per_model_summaries[label] = payload["model_comparison"].get(label, {})
    print(f"DONE {label}: {json.dumps(per_model_summaries[label])}", flush=True)

    del mdl, tok
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

merged = {
    "total_outputs": len(all_records),
    "genuine_outputs": sum(1 for r in all_records if r.is_genuine_model_output),
    "models": list(per_model_summaries.keys()),
    "quantization": "4-bit NF4 (bitsandbytes)",
    "environment": "Kaggle Free GPU (T4/P100)",
    "model_comparison": em.compute_model_comparison(all_records),
    "grading_consistency": em.compute_grading_consistency(all_records),
    "records": [dataclasses.asdict(r) for r in all_records],
}
(WORK / "kaggle_eval_merged.json").write_text(json.dumps(merged, indent=2), encoding="utf-8")
(WORK / "kaggle_eval_summary.json").write_text(
    json.dumps({k: v for k, v in merged.items() if k != "records"}, indent=2), encoding="utf-8"
)
print("\nALL_DONE_SUMMARY:", json.dumps({k: v for k, v in merged.items() if k != "records"}, indent=2), flush=True)
