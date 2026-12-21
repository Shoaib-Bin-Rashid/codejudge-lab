#!/usr/bin/env python3
"""Genuine AI Model Evaluation Runner & Provenance Auditor for CodeJudge-Lab.

Evaluates candidate patches produced by local or user-authorized LLMs against
tasks/repo_regression/ in isolated temporary workspaces, recording cryptographic
prompt/response provenance, model-wise comparison tables, repeated-run grading
consistency, and judge false-positive / false-negative matrices.

Strict Integrity Rule:
  - Never fabricates or simulates genuine model outputs.
  - Only records `is_genuine_model_output=True` for real model responses from
    an explicitly invoked local runtime (`ollama`, `llama-cli`) or authorized API
    (`openai-compat`). Unit-test mocks are permanently stamped `is_genuine_model_output=False`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable, Sequence

ROOT = Path(__file__).resolve().parent.parent
REPO_REG_DIR = ROOT / "tasks" / "repo_regression"


@dataclass(frozen=True)
class ModelEvalRecord:
    task_id: str
    model_id: str
    provider: str
    model_version: str
    temperature: float
    run_index: int
    prompt_sha256: str
    response_sha256: str
    latency_ms: float
    patch_extracted: bool
    patch_applied: bool
    regression_status: str  # PASS | TEST_FAILURE | MODEL_FORMAT_ERROR | RUNNER_ERROR
    unrelated_status: str   # PASS | TEST_FAILURE | MODEL_FORMAT_ERROR | RUNNER_ERROR
    overall_pass: bool
    is_genuine_model_output: bool
    error_detail: str = ""


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_candidate_prompt(task_dir: Path) -> str:
    """Build candidate-facing prompt strictly excluding solutions/ and eval_tests/."""
    problem = (task_dir / "problem.md").read_text(encoding="utf-8")
    acceptance = (task_dir / "acceptance_criteria.md").read_text(encoding="utf-8")
    files_blob: list[str] = []
    baseline = task_dir / "baseline"
    for p in sorted(baseline.rglob("*")):
        if p.is_file():
            rel = p.relative_to(baseline).as_posix()
            files_blob.append(f"### FILE: {rel}\n```python\n{p.read_text(encoding='utf-8')}```")
    return (
        "You are fixing a repository-level software engineering defect.\n"
        "Return ONLY a standard unified git diff (-p1 format, paths starting with a/ and b/) "
        "inside a ```diff code fence.\n\n"
        f"{problem}\n\n## Acceptance Criteria\n{acceptance}\n\n"
        "## Repository Baseline Files\n" + "\n\n".join(files_blob)
    )


def extract_unified_diff(raw_response: str) -> str | None:
    """Extract unified diff block from fenced markdown or raw diff output."""
    m = re.search(r"```(?:diff|patch)?\s*\n(.*?)```", raw_response, re.DOTALL)
    candidate = m.group(1) if m else raw_response
    if "--- a/" in candidate and "+++ b/" in candidate:
        return candidate.strip() + "\n"
    return None


def _classify_rc(rc: int) -> str:
    if rc == 0:
        return "PASS"
    if rc == 1:
        return "TEST_FAILURE"
    return "RUNNER_ERROR"


def evaluate_patch_isolated(
    task_dir: Path,
    patch_text: str | None,
    pytest_exe: str,
) -> tuple[bool, str, str, str]:
    """Apply extracted patch in a fresh temp copy and execute regression + unrelated suites."""
    if not patch_text:
        return False, "MODEL_FORMAT_ERROR", "MODEL_FORMAT_ERROR", "No unified diff extracted"
    with tempfile.TemporaryDirectory(prefix=f"cj_llm_{task_dir.name}_") as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(task_dir / "baseline", work)
        eval_dst = work / "_eval_tests"
        shutil.copytree(task_dir / "eval_tests", eval_dst)
        patch_file = Path(tmp) / "candidate.patch"
        patch_file.write_text(patch_text, encoding="utf-8")

        ap = subprocess.run(
            ["git", "apply", "--unsafe-paths", str(patch_file)],
            cwd=work,
            capture_output=True,
            text=True,
            timeout=15,
        )
        if ap.returncode != 0:
            return False, "MODEL_FORMAT_ERROR", "MODEL_FORMAT_ERROR", f"git apply failed: {ap.stderr.strip()}"

        env = {"PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin", "PYTHONPATH": str(work)}
        r1 = subprocess.run([pytest_exe, "-q", "--tb=line", str(eval_dst / "test_regression.py")], cwd=work, env=env, capture_output=True, text=True, timeout=30)
        r2 = subprocess.run([pytest_exe, "-q", "--tb=line", str(eval_dst / "test_unrelated.py")], cwd=work, env=env, capture_output=True, text=True, timeout=30)
        return True, _classify_rc(r1.returncode), _classify_rc(r2.returncode), ""


def call_ollama(model_id: str, prompt: str, temperature: float = 0.0, host: str = "http://127.0.0.1:11434") -> tuple[str, str]:
    payload = json.dumps({"model": model_id, "prompt": prompt, "stream": False, "options": {"temperature": temperature}}).encode("utf-8")
    req = urllib.request.Request(f"{host.rstrip('/')}/api/generate", data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return str(body.get("response", "")), str(body.get("model", model_id))


def call_llama_cli(model_path: str, prompt: str, temperature: float = 0.0) -> tuple[str, str]:
    llama_bin = shutil.which("llama-cli") or "/opt/homebrew/bin/llama-cli"
    proc = subprocess.run(
        [
            llama_bin,
            "-m", model_path,
            "-c", "4096",
            "--temp", str(temperature),
            "-n", "1024",
            "--single-turn",
            "--simple-io",
            "--no-display-prompt",
            "-p", prompt,
        ],
        capture_output=True,
        text=True,
        timeout=240,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"llama-cli exited {proc.returncode}: {proc.stderr.strip()}")
    return proc.stdout, Path(model_path).name


def call_openai_compat(model_id: str, prompt: str, temperature: float = 0.0) -> tuple[str, str]:
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    api_key = os.environ.get("OPENAI_API_KEY", "")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")
    payload = json.dumps({
        "model": model_id,
        "temperature": temperature,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{base}/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    content = body["choices"][0]["message"]["content"]
    return str(content), str(body.get("model", model_id))


def evaluate_with_callable(
    task_dirs: Sequence[Path],
    model_id: str,
    provider: str,
    infer_fn: Callable[[Path, str], tuple[str, str]],
    *,
    temperature: float = 0.0,
    repeats: int = 1,
    is_genuine: bool = True,
    pytest_exe: str = "pytest",
) -> list[ModelEvalRecord]:
    records: list[ModelEvalRecord] = []
    for tdir in task_dirs:
        prompt = build_candidate_prompt(tdir)
        p_hash = sha256_text(prompt)
        for r_idx in range(1, repeats + 1):
            t0 = time.perf_counter()
            raw, version = infer_fn(tdir, prompt)
            lat = round((time.perf_counter() - t0) * 1000, 2)
            diff_text = extract_unified_diff(raw)
            applied, reg_st, unr_st, err = evaluate_patch_isolated(tdir, diff_text, pytest_exe)
            overall = applied and reg_st == "PASS" and unr_st == "PASS"
            records.append(
                ModelEvalRecord(
                    task_id=tdir.name,
                    model_id=model_id,
                    provider=provider,
                    model_version=version,
                    temperature=temperature,
                    run_index=r_idx,
                    prompt_sha256=p_hash,
                    response_sha256=sha256_text(raw),
                    latency_ms=lat,
                    patch_extracted=diff_text is not None,
                    patch_applied=applied,
                    regression_status=reg_st,
                    unrelated_status=unr_st,
                    overall_pass=overall,
                    is_genuine_model_output=is_genuine,
                    error_detail=err,
                )
            )
    return records


def compute_model_comparison(records: Sequence[ModelEvalRecord]) -> dict[str, dict[str, Any]]:
    by_model: dict[str, list[ModelEvalRecord]] = {}
    for r in records:
        by_model.setdefault(r.model_id, []).append(r)

    summary: dict[str, dict[str, Any]] = {}
    for mid, items in sorted(by_model.items()):
        n = len(items)
        passed = sum(1 for x in items if x.overall_pass)
        applied = sum(1 for x in items if x.patch_applied)
        model_format_errs = sum(1 for x in items if not x.patch_applied)
        runner_errs = sum(
            1 for x in items
            if x.patch_applied and (x.regression_status == "RUNNER_ERROR" or x.unrelated_status == "RUNNER_ERROR")
        )
        unr_fails = sum(1 for x in items if x.patch_applied and x.unrelated_status != "PASS")
        lats = sorted(x.latency_ms for x in items)
        summary[mid] = {
            "total_outputs": n,
            "genuine_outputs": sum(1 for x in items if x.is_genuine_model_output),
            "passed": passed,
            "pass_rate": round(passed / n, 4) if n else 0.0,
            "patch_apply_rate": round(applied / n, 4) if n else 0.0,
            "model_format_errors": model_format_errs,
            "runner_errors": runner_errs,
            "unrelated_regressions": unr_fails,
            "median_latency_ms": lats[n // 2] if n else 0.0,
        }
    return summary


def compute_grading_consistency(records: Sequence[ModelEvalRecord]) -> dict[str, Any]:
    grouped: dict[tuple[str, str], list[bool]] = {}
    for r in records:
        grouped.setdefault((r.model_id, r.task_id), []).append(r.overall_pass)
    multi = {k: v for k, v in grouped.items() if len(v) >= 2}
    consistent = sum(1 for v in multi.values() if len(set(v)) == 1)
    total = len(multi)
    return {
        "repeated_pairs": total,
        "consistent_pairs": consistent,
        "consistency_rate": round(consistent / total, 4) if total else None,
    }


def compute_fp_fn_matrix(
    predicted_pass: Sequence[bool],
    ground_truth_pass: Sequence[bool],
) -> dict[str, Any]:
    """Compare an automated or LLM grader's verdicts against ground-truth test verdicts."""
    if len(predicted_pass) != len(ground_truth_pass) or not predicted_pass:
        raise ValueError("Sequences must be non-empty and equal length")
    tp = sum(1 for p, g in zip(predicted_pass, ground_truth_pass) if p and g)
    fp = sum(1 for p, g in zip(predicted_pass, ground_truth_pass) if p and not g)
    tn = sum(1 for p, g in zip(predicted_pass, ground_truth_pass) if not p and not g)
    fn = sum(1 for p, g in zip(predicted_pass, ground_truth_pass) if not p and g)
    neg = fp + tn
    pos = tp + fn
    return {
        "total": len(predicted_pass),
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "false_positive_rate": f"{fp}/{neg}" if neg else "0/0",
        "false_negative_rate": f"{fn}/{pos}" if pos else "0/0",
        "precision": round(tp / (tp + fp), 4) if (tp + fp) else 0.0,
        "recall": round(tp / pos, 4) if pos else 0.0,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run genuine AI model evaluation against CodeJudge-Lab repo regression tasks.")
    parser.add_argument("--provider", choices=("ollama", "llama-cli", "openai-compat"), required=True)
    parser.add_argument("--model", required=True, help="Model name (ollama/openai-compat) or GGUF path (llama-cli)")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "model_eval_runs.json")
    parser.add_argument("--pytest", default=shutil.which("pytest") or "/Users/shoaib/Workspace/hack-the-env/bin/pytest")
    args = parser.parse_args(argv)

    task_dirs = sorted(d for d in REPO_REG_DIR.iterdir() if d.is_dir() and not d.name.startswith("_"))
    if args.provider == "ollama":
        infer = lambda _t, p: call_ollama(args.model, p, temperature=args.temperature)
    elif args.provider == "llama-cli":
        infer = lambda _t, p: call_llama_cli(args.model, p, temperature=args.temperature)
    else:
        infer = lambda _t, p: call_openai_compat(args.model, p, temperature=args.temperature)

    recs = evaluate_with_callable(
        task_dirs,
        model_id=args.model,
        provider=args.provider,
        infer_fn=infer,
        temperature=args.temperature,
        repeats=args.repeats,
        is_genuine=True,
        pytest_exe=args.pytest,
    )
    payload = {
        "model_comparison": compute_model_comparison(recs),
        "grading_consistency": compute_grading_consistency(recs),
        "records": [asdict(r) for r in recs],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload["model_comparison"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
