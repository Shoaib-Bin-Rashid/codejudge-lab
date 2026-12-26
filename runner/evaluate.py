#!/usr/bin/env python3
"""Deterministic multi-language benchmark evaluator for CodeJudge-Lab.

Evaluates every task across three implementations:
  1. reference      (MUST PASS 100%)
  2. valid_alt      (MUST PASS 100%)
  3. flawed_subtle  (MUST FAIL >= 1 targeted edge-case test)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leak_check  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TASKS_DIR = ROOT / "tasks"
VARIANTS = ("reference", "valid_alt", "flawed_subtle")
EXPECTED_PASS = {
    "reference": True,
    "valid_alt": True,
    "flawed_subtle": False,
}


@dataclass
class RunResult:
    task_id: str
    language: str
    variant: str
    expected_pass: bool
    actual_pass: bool
    invariant_ok: bool
    passed_tests: int
    failed_tests: int
    duration_ms: float
    summary: str
    failed_test_names: list[str] = field(default_factory=list)


def find_pytest_cmd() -> list[str]:
    env_pytest = os.environ.get("CODEJUDGE_PYTEST")
    if env_pytest and Path(env_pytest).exists():
        return [env_pytest]
    which_pytest = shutil.which("pytest")
    if which_pytest:
        return [which_pytest]
    return [sys.executable, "-m", "pytest"]


def find_cxx_compiler() -> str:
    for candidate in ("clang++", "g++"):
        path = shutil.which(candidate)
        if path:
            return path
    raise RuntimeError("No C++17 compiler (clang++ or g++) found in PATH")


def parse_pytest_counts(output: str) -> tuple[int, int]:
    passed = 0
    failed = 0
    m_pass = re.search(r"(\d+)\s+passed", output)
    m_fail = re.search(r"(\d+)\s+failed", output)
    m_err = re.search(r"(\d+)\s+error", output)
    if m_pass:
        passed = int(m_pass.group(1))
    if m_fail:
        failed += int(m_fail.group(1))
    if m_err:
        failed += int(m_err.group(1))
    return passed, failed


def run_python_task(task_dir: Path, variant: str) -> RunResult:
    task_id = task_dir.name
    test_file = task_dir / "tests" / "test_task.py"
    env = os.environ.copy()
    env["CODEJUDGE_IMPL"] = variant
    env["PYTHONPATH"] = str(TASKS_DIR / "python")

    cmd = [*find_pytest_cmd(), str(test_file), "-q", "--tb=line", "--no-header", "-rfE", "-p", "no:cacheprovider"]
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    combined = (proc.stdout + "\n" + proc.stderr).strip()
    passed, failed = parse_pytest_counts(combined)
    actual_pass = proc.returncode == 0 and passed > 0 and failed == 0
    expected = EXPECTED_PASS[variant]
    last_line = combined.splitlines()[-1] if combined else f"exit={proc.returncode}"
    failed_names = re.findall(r"^(?:FAILED|ERROR) \S+::(\w+)", combined, flags=re.M)

    return RunResult(
        task_id=task_id,
        language="python",
        variant=variant,
        expected_pass=expected,
        actual_pass=actual_pass,
        invariant_ok=(actual_pass == expected),
        passed_tests=passed,
        failed_tests=failed,
        duration_ms=round(elapsed_ms, 2),
        summary=last_line[:180],
        failed_test_names=failed_names,
    )


def run_cpp_task(task_dir: Path, variant: str) -> RunResult:
    task_id = task_dir.name
    compiler = find_cxx_compiler()
    header_map = {
        "reference": "reference.hpp",
        "valid_alt": "candidates/valid_alt.hpp",
        "flawed_subtle": "candidates/flawed_subtle.hpp",
    }
    header_rel = header_map[variant]
    expected = EXPECTED_PASS[variant]

    t0 = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix=f"cj_{task_id}_") as tmpdir:
        out_bin = Path(tmpdir) / "runner_bin"
        compile_cmd = [
            compiler,
            "-std=c++17",
            "-O2",
            "-Wall",
            "-Wextra",
            f"-I{task_dir}",
            f'-DCODEJUDGE_HEADER="{header_rel}"',
            str(task_dir / "tests.cpp"),
            "-o",
            str(out_bin),
        ]
        comp = subprocess.run(compile_cmd, capture_output=True, text=True, timeout=60)
        if comp.returncode != 0:
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            err = (comp.stderr or comp.stdout).strip().splitlines()[:3]
            return RunResult(
                task_id=task_id,
                language="cpp",
                variant=variant,
                expected_pass=expected,
                actual_pass=False,
                invariant_ok=False,
                passed_tests=0,
                failed_tests=1,
                duration_ms=round(elapsed_ms, 2),
                summary=f"COMPILE_ERROR: {' | '.join(err)}"[:180],
            )

        proc = subprocess.run([str(out_bin)], capture_output=True, text=True, timeout=30)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0

    combined = (proc.stdout + "\n" + proc.stderr).strip()
    m = re.search(r"TESTS_PASSED=(\d+)\s+TESTS_FAILED=(\d+)", combined)
    passed = int(m.group(1)) if m else 0
    failed = int(m.group(2)) if m else (0 if proc.returncode == 0 else 1)
    actual_pass = proc.returncode == 0 and passed > 0 and failed == 0
    summary_line = combined.splitlines()[-1] if combined else f"exit={proc.returncode}"
    failed_names = re.findall(r"^FAIL(?:\([^)]*\))?: (.+)$", combined, flags=re.M)

    return RunResult(
        task_id=task_id,
        language="cpp",
        variant=variant,
        expected_pass=expected,
        actual_pass=actual_pass,
        invariant_ok=(actual_pass == expected),
        passed_tests=passed,
        failed_tests=failed,
        duration_ms=round(elapsed_ms, 2),
        summary=summary_line[:180],
        failed_test_names=failed_names,
    )


def run_ts_task(task_dir: Path, variant: str) -> RunResult:
    task_id = task_dir.name
    test_file = task_dir / "tests" / "task.test.ts"
    env = os.environ.copy()
    env["CODEJUDGE_IMPL"] = variant
    expected = EXPECTED_PASS[variant]

    vitest_bin = ROOT / "node_modules" / ".bin" / "vitest"
    cmd = (
        [str(vitest_bin), "run", str(test_file), "--reporter=json"]
        if vitest_bin.exists()
        else ["npx", "vitest", "run", str(test_file), "--reporter=json"]
    )
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    passed = 0
    failed = 0
    failed_names: list[str] = []
    summary = f"exit={proc.returncode}"
    stdout = proc.stdout.strip()
    json_start = stdout.find("{")
    if json_start != -1:
        try:
            payload = json.loads(stdout[json_start:])
            passed = int(payload.get("numPassedTests", 0))
            failed = int(payload.get("numFailedTests", 0))
            failed_names = [
                a.get("title", "")
                for f in payload.get("testResults", [])
                for a in f.get("assertionResults", [])
                if a.get("status") == "failed"
            ]
            summary = f"{passed} passed, {failed} failed"
        except json.JSONDecodeError:
            summary = (proc.stderr or stdout).splitlines()[-1][:180] if (proc.stderr or stdout) else summary
    else:
        combined = (proc.stdout + "\n" + proc.stderr).strip()
        if combined:
            summary = combined.splitlines()[-1][:180]

    actual_pass = proc.returncode == 0 and passed > 0 and failed == 0
    return RunResult(
        task_id=task_id,
        language="typescript",
        variant=variant,
        expected_pass=expected,
        actual_pass=actual_pass,
        invariant_ok=(actual_pass == expected),
        passed_tests=passed,
        failed_tests=failed,
        duration_ms=round(elapsed_ms, 2),
        summary=summary[:180],
        failed_test_names=failed_names,
    )


def discover_tasks(lang_filter: str | None, task_filter: str | None) -> list[tuple[str, Path]]:
    found: list[tuple[str, Path]] = []
    langs = [lang_filter] if lang_filter else ["python", "cpp", "typescript"]
    for lang in langs:
        lang_dir = TASKS_DIR / lang
        if not lang_dir.exists():
            continue
        for entry in sorted(lang_dir.iterdir()):
            if not entry.is_dir() or entry.name.startswith("_") or entry.name.startswith("."):
                continue
            if task_filter and entry.name != task_filter:
                continue
            found.append((lang, entry))
    return found


def write_markdown_report(results: list[RunResult], report_path: Path) -> None:
    tasks_seen: dict[str, dict[str, RunResult]] = {}
    for r in results:
        tasks_seen.setdefault(r.task_id, {})[r.variant] = r

    total_tasks = len(tasks_seen)
    total_runs = len(results)
    invariants_ok = sum(1 for r in results if r.invariant_ok)
    total_ref_tests = sum(
        v["reference"].passed_tests for v in tasks_seen.values() if "reference" in v
    )

    by_lang: dict[str, dict[str, int]] = {}
    for tid, vmap in tasks_seen.items():
        lang = next(iter(vmap.values())).language
        stats = by_lang.setdefault(lang, {"tasks": 0, "tests": 0, "runs_ok": 0, "runs": 0})
        stats["tasks"] += 1
        if "reference" in vmap:
            stats["tests"] += vmap["reference"].passed_tests
        for r in vmap.values():
            stats["runs"] += 1
            if r.invariant_ok:
                stats["runs_ok"] += 1

    lines = [
        "# CodeJudge-Lab - Core Task Control-Run Report",
        "",
        f"- **Generated (UTC):** `{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}`",
        "- Generated by `runner/evaluate.py --all`. Tasks and all three solutions per task are written by the author; this is a self-check of the test suites, not a model evaluation.",
        f"- **Tasks:** `{total_tasks}`",
        f"- **Tests (sum over reference suites):** `{total_ref_tests}`",
        f"- **Runs:** `{total_runs}` (`{invariants_ok}/{total_runs}` with the expected outcome: reference and valid alternative pass, flawed solution fails)",
        "",
        "## Language Breakdown",
        "",
        "| Language | Tasks | Tests | Runs as expected |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for lang in ("python", "cpp", "typescript"):
        if lang in by_lang:
            s = by_lang[lang]
            lines.append(f"| `{lang}` | {s['tasks']} | {s['tests']} | {s['runs_ok']}/{s['runs']} |")

    lines.extend([
        "",
        "## Per-Task Matrix",
        "",
        "| Task ID | Lang | Reference (expect PASS) | Valid alternative (expect PASS) | Flawed solution (expect FAIL) | All as expected? |",
        "| :--- | :--- | :--- | :--- | :--- | :---: |",
    ])
    for tid in sorted(tasks_seen):
        vmap = tasks_seen[tid]
        lang = next(iter(vmap.values())).language
        ref = vmap.get("reference")
        alt = vmap.get("valid_alt")
        flw = vmap.get("flawed_subtle")
        ref_str = f"PASS ({ref.passed_tests}/{ref.passed_tests + ref.failed_tests})" if ref and ref.actual_pass else "FAIL"
        alt_str = f"PASS ({alt.passed_tests}/{alt.passed_tests + alt.failed_tests})" if alt and alt.actual_pass else "FAIL"
        flw_str = f"CAUGHT ({flw.failed_tests} failed / {flw.passed_tests} passed)" if flw and not flw.actual_pass else "MISSED (PASS)"
        ok = all(r.invariant_ok for r in vmap.values())
        lines.append(f"| `{tid}` | `{lang}` | {ref_str} | {alt_str} | {flw_str} | {'yes' if ok else 'NO'} |")

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="CodeJudge-Lab multi-language benchmark evaluator")
    parser.add_argument("--all", action="store_true", help="Evaluate all tasks across all languages")
    parser.add_argument("--lang", choices=["python", "cpp", "typescript"], help="Filter by language")
    parser.add_argument("--task", help="Evaluate a single task by directory name")
    parser.add_argument("--output", type=Path, help="Path to write JSON summary")
    parser.add_argument("--report", type=Path, help="Path to write Markdown report")
    args = parser.parse_args()

    tasks = discover_tasks(args.lang, args.task)
    if not tasks:
        print("No matching tasks found.", file=sys.stderr)
        return 2

    leaks = leak_check.scan_all()
    if leaks:
        for msg in leaks:
            print(f"LEAK: {msg}", file=sys.stderr)
        print(f"Leak check failed: {len(leaks)} solver-visible file(s) label their defect or reference answers.", file=sys.stderr)
        return 1

    results: list[RunResult] = []
    runners = {
        "python": run_python_task,
        "cpp": run_cpp_task,
        "typescript": run_ts_task,
    }

    for lang, task_dir in tasks:
        runner_fn = runners[lang]
        for variant in VARIANTS:
            res = runner_fn(task_dir, variant)
            results.append(res)
            status = "OK" if res.invariant_ok else "VIOLATION"
            outcome = "PASS" if res.actual_pass else "FAIL"
            print(
                f"[{status:9s}] {res.task_id:30s} | {variant:13s} | {outcome:4s} "
                f"({res.passed_tests}p/{res.failed_tests}f, {res.duration_ms:.1f}ms)"
            )

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "generated_utc": datetime.now(timezone.utc).isoformat(),
            "total_tasks": len(tasks),
            "total_runs": len(results),
            "invariants_passed": sum(1 for r in results if r.invariant_ok),
            "total_reference_tests": sum(r.passed_tests for r in results if r.variant == "reference"),
            "results": [asdict(r) for r in results],
        }
        args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    if args.report:
        write_markdown_report(results, args.report)

    violations = [r for r in results if not r.invariant_ok]
    print(f"\nSummary: {len(results) - len(violations)}/{len(results)} invariants verified across {len(tasks)} tasks.")
    return 0 if not violations else 1


if __name__ == "__main__":
    raise SystemExit(main())
