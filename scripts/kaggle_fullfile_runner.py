#!/usr/bin/env python3
"""CodeJudge-Lab v2 Full-File Rewrite Eval Kernel for Kaggle Free GPU (T4 / P100).

Tests the exact same 3 stronger open-weight coding models (Qwen2.5-Coder-7B,
DeepSeek-Coder-6.7B, Qwen2.5-Coder-14B, 4-bit NF4) using a structured
FULL-FILE replacement harness (instead of raw -p1 unified git diffs) across
30 multi-file repo regression tasks (reg_01..reg_30) to separate true coding
ability from unified-diff line-number formatting errors.
"""
from __future__ import annotations

import gc
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

WORK = Path("/kaggle/working")
REPO_DIR = WORK / "codejudge-lab"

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

import torch  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig  # noqa: E402

TASK_DIRS = sorted(
    d for d in (REPO_DIR / "tasks" / "repo_regression").iterdir()
    if d.is_dir() and not d.name.startswith("_")
)
print(f"CUDA={torch.cuda.is_available()} tasks={len(TASK_DIRS)}", flush=True)


def pick_target_file(task_dir: Path) -> Path:
    patch_txt = (task_dir / "solutions" / "reference.patch").read_text(encoding="utf-8")
    m = re.search(r"^\+\+\+ b/(.+)$", patch_txt, re.MULTILINE)
    if m:
        rel = m.group(1).strip()
        p = task_dir / "baseline" / rel
        if p.is_file():
            return p
    # Fallback: largest non-health .py file
    cands = [p for p in sorted((task_dir / "baseline").rglob("*.py")) if p.name not in ("__init__.py", "health.py")]
    return cands[0]


def build_prompt(task_dir: Path, target_rel: str, target_src: str) -> str:
    problem = (task_dir / "problem.md").read_text(encoding="utf-8")
    acc = (task_dir / "acceptance_criteria.md").read_text(encoding="utf-8")
    return (
        "Fix the defect in the Python file below.\n"
        f"Return ONLY the complete corrected contents of `{target_rel}` inside a single ```python code block.\n"
        "Do NOT output a git diff. Preserve all existing public function signatures.\n\n"
        f"{problem}\n\n## Acceptance Criteria\n{acc}\n\n"
        f"## Current `{target_rel}`\n```python\n{target_src}```\n"
    )


def extract_python_block(raw: str) -> str | None:
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", raw, re.DOTALL)
    if blocks:
        return max(blocks, key=len).strip() + "\n"
    if "def " in raw or "class " in raw:
        return raw.strip() + "\n"
    return None


def eval_full_file(task_dir: Path, target_rel: str, code: str | None) -> tuple[bool, str, str]:
    if not code:
        return False, "MODEL_FORMAT_ERROR", "MODEL_FORMAT_ERROR"
    with tempfile.TemporaryDirectory(prefix=f"cj_ff_{task_dir.name}_") as tmp:
        w = Path(tmp) / "repo"
        shutil.copytree(task_dir / "baseline", w)
        eval_dst = w / "_eval_tests"
        shutil.copytree(task_dir / "eval_tests", eval_dst)
        (w / target_rel).write_text(code, encoding="utf-8")
        pytest_exe = shutil.which("pytest") or "pytest"
        env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "PYTHONPATH": str(w)}
        r1 = subprocess.run([pytest_exe, "-q", "--tb=line", str(eval_dst / "test_regression.py")], cwd=w, env=env, capture_output=True, text=True, timeout=30)
        r2 = subprocess.run([pytest_exe, "-q", "--tb=line", str(eval_dst / "test_unrelated.py")], cwd=w, env=env, capture_output=True, text=True, timeout=30)
        cls = lambda rc: "PASS" if rc == 0 else ("TEST_FAILURE" if rc == 1 else "RUNNER_ERROR")
        return True, cls(r1.returncode), cls(r2.returncode)


MODELS = [
    ("Qwen/Qwen2.5-Coder-7B-Instruct", "qwen2.5-coder-7b-fullfile-nf4"),
    ("deepseek-ai/deepseek-coder-6.7b-instruct", "deepseek-coder-6.7b-fullfile-nf4"),
    ("Qwen/Qwen2.5-Coder-14B-Instruct", "qwen2.5-coder-14b-fullfile-nf4"),
]

all_recs = []
summary = {}

for hf_id, label in MODELS:
    print(f"\n=== LOADING {hf_id} ({label}) ===", flush=True)
    bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.float16)
    tok = AutoTokenizer.from_pretrained(hf_id, trust_remote_code=False)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    mdl = AutoModelForCausalLM.from_pretrained(hf_id, quantization_config=bnb, device_map="auto", torch_dtype=torch.float16, trust_remote_code=False)
    mdl.eval()

    m_recs = []
    for td in TASK_DIRS:
        tgt = pick_target_file(td)
        rel = tgt.relative_to(td / "baseline").as_posix()
        src = tgt.read_text(encoding="utf-8")
        prompt = build_prompt(td, rel, src)
        p_sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        t0 = time.perf_counter()
        messages = [{"role": "user", "content": prompt}]
        rendered = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True) if tok.chat_template else prompt
        inputs = tok(rendered, return_tensors="pt", truncation=True, max_length=3072).to(mdl.device)
        with torch.no_grad():
            out = mdl.generate(**inputs, max_new_tokens=768, do_sample=False, pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
        raw = tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
        lat = round((time.perf_counter() - t0) * 1000, 2)
        code = extract_python_block(raw)
        ok_ext, reg_st, unr_st = eval_full_file(td, rel, code)
        rec = {
            "task_id": td.name,
            "target_file": rel,
            "model_id": label,
            "hf_id": hf_id,
            "harness": "full_file_rewrite",
            "temperature": 0.0,
            "prompt_sha256": p_sha,
            "response_sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
            "latency_ms": lat,
            "code_extracted": ok_ext,
            "regression_status": reg_st,
            "unrelated_status": unr_st,
            "overall_pass": ok_ext and reg_st == "PASS" and unr_st == "PASS",
            "is_genuine_model_output": True,
        }
        m_recs.append(rec)
        all_recs.append(rec)

    passed = sum(1 for r in m_recs if r["overall_pass"])
    fmt_err = sum(1 for r in m_recs if not r["code_extracted"])
    run_err = sum(1 for r in m_recs if r["code_extracted"] and (r["regression_status"] == "RUNNER_ERROR" or r["unrelated_status"] == "RUNNER_ERROR"))
    unr_fail = sum(1 for r in m_recs if r["code_extracted"] and r["unrelated_status"] != "PASS")
    summary[label] = {
        "total_outputs": len(m_recs),
        "passed": passed,
        "pass_rate": round(passed / len(m_recs), 4),
        "code_extracted": sum(1 for r in m_recs if r["code_extracted"]),
        "model_format_errors": fmt_err,
        "runner_errors": run_err,
        "unrelated_regressions": unr_fail,
    }
    print(f"DONE {label}: {json.dumps(summary[label])}", flush=True)
    del mdl, tok
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

out_summary = {
    "harness": "full_file_rewrite",
    "quantization": "4-bit NF4 (bitsandbytes)",
    "environment": "Kaggle Free GPU (T4/P100)",
    "total_outputs": len(all_recs),
    "genuine_outputs": len(all_recs),
    "model_comparison": summary,
}
(WORK / "fullfile_eval_summary.json").write_text(json.dumps(out_summary, indent=2), encoding="utf-8")
(WORK / "fullfile_eval_merged.json").write_text(json.dumps({**out_summary, "records": all_recs}, indent=2), encoding="utf-8")
print("ALL_FULLFILE_DONE:", json.dumps(out_summary, indent=2), flush=True)
