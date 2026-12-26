#!/usr/bin/env python3
"""Isolated repository-level regression task evaluator (P2b / P2c).

For each task under tasks/repo_regression/<task_id>/:
  - Candidate-facing material: problem.md, acceptance_criteria.md, baseline/
  - Evaluator-only material (outside candidate-facing dir):
      solutions/metadata.json
      solutions/reference.patch
      solutions/valid_alt.patch
      solutions/plausible_wrong.patch
      solutions/rubric.md
      eval_tests/test_regression.py   (focused tests targeting the bug)
      eval_tests/test_unrelated.py    (unrelated regression suite)

Invariants enforced per task across N clean isolated runs (default 3):
  1. baseline:        test_regression FAILS (assertion/intended error), test_unrelated PASSES
  2. reference.patch: test_regression PASSES, test_unrelated PASSES
  3. valid_alt.patch: test_regression PASSES, test_unrelated PASSES
  4. plausible_wrong: test_regression FAILS, test_unrelated PASSES (or fails without false pass)
  5. Distinguishes RUNNER_ERROR (patch apply failure / import syntax crash / exit >= 2)
     from TEST_FAILURE (exit == 1) and PASS (exit == 0).
  6. Reports exact false-pass and false-rejection counts with denominators, plus 3-run agreement.
  7. Before any run, solver-visible files (problem.md, acceptance_criteria.md, baseline/) are
     scanned with runner/leak_check.py; a defect label or answer reference aborts the run.

Exit code is 0 only if every fixture satisfies invariants 1-4 in every repeat, no valid patch is
rejected, no negative control is accepted, and there are no runner errors or leaks.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leak_check  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REPO_REG_DIR = ROOT / "tasks" / "repo_regression"


@dataclass
class RunOutcome:
    task_id: str
    variant: str
    run_index: int
    patch_ok: bool
    regression_status: str  # PASS | TEST_FAILURE | RUNNER_ERROR
    unrelated_status: str   # PASS | TEST_FAILURE | RUNNER_ERROR
    duration_ms: float
    regression_summary: str
    unrelated_summary: str


def _classify_pytest_exit(rc: int) -> str:
    if rc == 0:
        return "PASS"
    if rc == 1:
        return "TEST_FAILURE"
    return "RUNNER_ERROR"


def _run_pytest(cwd: Path, test_file: Path, pytest_exe: str) -> tuple[str, str]:
    proc = subprocess.run(
        [pytest_exe, "-q", "--tb=line", str(test_file)],
        cwd=cwd,
        env={"PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin", "PYTHONPATH": str(cwd)},
        capture_output=True,
        text=True,
        timeout=30,
    )
    lines = [ln.strip() for ln in (proc.stdout + "\n" + proc.stderr).splitlines() if ln.strip()]
    tail = lines[-1] if lines else f"rc={proc.returncode}"
    return _classify_pytest_exit(proc.returncode), tail


def evaluate_variant(task_dir: Path, variant: str, run_index: int, pytest_exe: str) -> RunOutcome:
    t0 = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix=f"cj_reg_{task_dir.name}_{variant}_") as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(task_dir / "baseline", work)
        # Copy eval tests into isolated temp workspace only (never stored inside baseline)
        eval_dst = work / "_eval_tests"
        shutil.copytree(task_dir / "eval_tests", eval_dst)

        patch_ok = True
        if variant != "baseline":
            patch_file = task_dir / "solutions" / f"{variant}.patch"
            p = subprocess.run(
                ["git", "apply", "--unsafe-paths", str(patch_file)],
                cwd=work,
                capture_output=True,
                text=True,
                timeout=15,
            )
            if p.returncode != 0:
                patch_ok = False
                return RunOutcome(
                    task_id=task_dir.name,
                    variant=variant,
                    run_index=run_index,
                    patch_ok=False,
                    regression_status="RUNNER_ERROR",
                    unrelated_status="RUNNER_ERROR",
                    duration_ms=round((time.perf_counter() - t0) * 1000, 2),
                    regression_summary=f"git apply failed: {p.stderr.strip()}",
                    unrelated_summary="skipped due to patch failure",
                )

        reg_status, reg_sum = _run_pytest(work, eval_dst / "test_regression.py", pytest_exe)
        unr_status, unr_sum = _run_pytest(work, eval_dst / "test_unrelated.py", pytest_exe)
        return RunOutcome(
            task_id=task_dir.name,
            variant=variant,
            run_index=run_index,
            patch_ok=patch_ok,
            regression_status=reg_status,
            unrelated_status=unr_status,
            duration_ms=round((time.perf_counter() - t0) * 1000, 2),
            regression_summary=reg_sum,
            unrelated_summary=unr_sum,
        )


class LeakError(RuntimeError):
    """A solver-visible fixture file labels its defect or references the answer files."""


def run_all(repeats: int = 3, pytest_exe: str = "pytest") -> dict[str, Any]:
    task_dirs = sorted(d for d in REPO_REG_DIR.iterdir() if d.is_dir() and not d.name.startswith("_"))
    variants = ("baseline", "reference", "valid_alt", "plausible_wrong")

    outcomes: list[RunOutcome] = []
    per_task: dict[str, dict[str, Any]] = {}

    false_rejections = 0
    valid_total = 0
    false_passes = 0
    invalid_total = 0
    runner_errors = 0
    unrelated_regressions = 0
    agreements = 0

    leaks = [msg for tdir in task_dirs for msg in leak_check.scan_fixture(tdir)]
    if leaks:
        raise LeakError("\n".join(leaks))

    for tdir in task_dirs:
        meta = json.loads((tdir / "solutions" / "metadata.json").read_text(encoding="utf-8"))

        task_runs: dict[str, list[RunOutcome]] = {v: [] for v in variants}
        for run_idx in range(1, repeats + 1):
            for v in variants:
                res = evaluate_variant(tdir, v, run_idx, pytest_exe)
                outcomes.append(res)
                task_runs[v].append(res)
                if res.regression_status == "RUNNER_ERROR" or res.unrelated_status == "RUNNER_ERROR":
                    runner_errors += 1

        # Evaluate invariants on run 1 + verify all `repeats` runs agree identically
        all_agree = True
        for v in variants:
            sigs = {(r.patch_ok, r.regression_status, r.unrelated_status) for r in task_runs[v]}
            if len(sigs) != 1:
                all_agree = False
        if all_agree:
            agreements += 1

        r_base = task_runs["baseline"][0]
        r_ref = task_runs["reference"][0]
        r_alt = task_runs["valid_alt"][0]
        r_wrong = task_runs["plausible_wrong"][0]

        for vr in (r_ref, r_alt):
            valid_total += 1
            if vr.regression_status != "PASS" or vr.unrelated_status != "PASS":
                false_rejections += 1
        for ir in (r_base, r_wrong):
            invalid_total += 1
            if ir.regression_status == "PASS":
                false_passes += 1
        for ur in (r_base, r_ref, r_alt):
            if ur.unrelated_status != "PASS":
                unrelated_regressions += 1

        task_ok = (
            r_base.regression_status == "TEST_FAILURE"
            and r_base.unrelated_status == "PASS"
            and r_ref.regression_status == "PASS"
            and r_ref.unrelated_status == "PASS"
            and r_alt.regression_status == "PASS"
            and r_alt.unrelated_status == "PASS"
            and r_wrong.regression_status == "TEST_FAILURE"
            and all_agree
        )
        per_task[tdir.name] = {
            "source_repo": meta["source_repo"],
            "source_revision": meta["source_revision"],
            "provenance": meta["provenance"],
            "license": meta["license"],
            "baseline": {"reg": r_base.regression_status, "unr": r_base.unrelated_status},
            "reference": {"reg": r_ref.regression_status, "unr": r_ref.unrelated_status},
            "valid_alt": {"reg": r_alt.regression_status, "unr": r_alt.unrelated_status},
            "plausible_wrong": {"reg": r_wrong.regression_status, "unr": r_wrong.unrelated_status},
            "clean_runs_agree": all_agree,
            "repeats": repeats,
            "task_ok": task_ok,
        }

    # Per-variant counts over every repeat (not only the first run of each fixture).
    breakdown: dict[str, dict[str, Any]] = {}
    for v in variants:
        runs = [o for o in outcomes if o.variant == v]
        breakdown[v] = {
            "expected_regression_result": "PASS" if v in ("reference", "valid_alt") else "TEST_FAILURE",
            "runs": len(runs),
            "regression_tests_passed": sum(1 for o in runs if o.regression_status == "PASS"),
            "regression_tests_failed": sum(1 for o in runs if o.regression_status == "TEST_FAILURE"),
            "unrelated_tests_passed": sum(1 for o in runs if o.unrelated_status == "PASS"),
            "runner_errors": sum(1 for o in runs if "RUNNER_ERROR" in (o.regression_status, o.unrelated_status)),
        }

    return {
        "total_tasks": len(task_dirs),
        "repeats_per_variant": repeats,
        "total_isolated_runs": len(outcomes),
        "tasks_passed": sum(1 for t in per_task.values() if t["task_ok"]),
        "clean_run_agreement": f"{agreements}/{len(task_dirs)}",
        "false_rejections": f"{false_rejections}/{valid_total}",
        "false_passes": f"{false_passes}/{invalid_total}",
        "runner_errors": runner_errors,
        "unrelated_regressions": unrelated_regressions,
        "variant_breakdown_all_repeats": breakdown,
        "per_task": per_task,
        "runs": [asdict(o) for o in outcomes],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run isolated repo-level regression benchmark.")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--pytest", default=shutil.which("pytest") or "pytest", help="pytest executable (absolute path if it is not on PATH)")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "repo_regression_30_3x.json")
    args = parser.parse_args(argv)

    try:
        summary = run_all(repeats=args.repeats, pytest_exe=args.pytest)
    except LeakError as exc:
        print(f"LEAK CHECK FAILED:\n{exc}", file=sys.stderr)
        return 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(
        f"REPO_REGRESSION: {summary['tasks_passed']}/{summary['total_tasks']} tasks OK | "
        f"clean_runs={summary['clean_run_agreement']} ({summary['total_isolated_runs']} runs) | "
        f"false_rejections={summary['false_rejections']} | false_passes={summary['false_passes']} | "
        f"runner_errors={summary['runner_errors']} | unrelated_regressions={summary['unrelated_regressions']}"
    )
    ok = (
        summary["tasks_passed"] == summary["total_tasks"]
        and summary["false_rejections"].startswith("0/")
        and summary["false_passes"].startswith("0/")
        and summary["runner_errors"] == 0
        and summary["unrelated_regressions"] == 0
    )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
