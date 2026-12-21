"""Unit tests for runner/evaluate_models.py using strictly labeled mock providers (is_genuine=False)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "runner"))

import evaluate_models as em  # noqa: E402

PYTEST_EXE = shutil.which("pytest") or "/Users/shoaib/Workspace/hack-the-env/bin/pytest"


def test_build_candidate_prompt_excludes_solution_leaks():
    tdir = ROOT / "tasks" / "repo_regression" / "reg_01_mlaudit_fsum_zero_variance"
    prompt = em.build_candidate_prompt(tdir)
    assert "pkg/calibration.py" in prompt
    assert "reference.patch" not in prompt
    assert "plausible_wrong" not in prompt


def test_extract_unified_diff_from_markdown_fence_and_rejects_prose():
    fenced = "Here is the patch:\n```diff\n--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-a\n+b\n```\n"
    assert em.extract_unified_diff(fenced) is not None
    assert em.extract_unified_diff("No diff here, just prose.") is None


def test_mock_provider_comparison_consistency_and_provenance():
    tdirs = sorted((ROOT / "tasks" / "repo_regression").iterdir())[:2]

    def mock_strong(tdir: Path, _prompt: str) -> tuple[str, str]:
        return "```diff\n" + (tdir / "solutions" / "reference.patch").read_text(encoding="utf-8") + "\n```", "mock-strong-v0"

    def mock_flawed(tdir: Path, _prompt: str) -> tuple[str, str]:
        return "```diff\n" + (tdir / "solutions" / "plausible_wrong.patch").read_text(encoding="utf-8") + "\n```", "mock-flawed-v0"

    r_strong = em.evaluate_with_callable(
        tdirs, "mock-strong", "mock-test-only", mock_strong, repeats=2, is_genuine=False, pytest_exe=PYTEST_EXE
    )
    r_flawed = em.evaluate_with_callable(
        tdirs, "mock-flawed", "mock-test-only", mock_flawed, repeats=2, is_genuine=False, pytest_exe=PYTEST_EXE
    )
    all_recs = r_strong + r_flawed
    assert all(r.is_genuine_model_output is False for r in all_recs)

    comp = em.compute_model_comparison(all_recs)
    assert comp["mock-strong"]["pass_rate"] == 1.0
    assert comp["mock-strong"]["genuine_outputs"] == 0
    assert comp["mock-flawed"]["pass_rate"] == 0.0
    assert comp["mock-flawed"]["patch_apply_rate"] == 1.0

    cons = em.compute_grading_consistency(all_recs)
    assert cons["repeated_pairs"] == 4
    assert cons["consistent_pairs"] == 4
    assert cons["consistency_rate"] == 1.0


def test_fp_fn_matrix_exact_denominators():
    mat = em.compute_fp_fn_matrix(
        predicted_pass=[True, True, False, False, True],
        ground_truth_pass=[True, False, False, True, False],
    )
    assert mat["tp"] == 1 and mat["fp"] == 2 and mat["tn"] == 1 and mat["fn"] == 1
    assert mat["false_positive_rate"] == "2/3"
    assert mat["false_negative_rate"] == "1/2"
    assert mat["precision"] == pytest.approx(1 / 3, abs=1e-4)
    assert mat["recall"] == pytest.approx(0.5, abs=1e-4)


def test_invalid_model_output_classified_as_format_error_not_runner_error():
    tdirs = sorted((ROOT / "tasks" / "repo_regression").iterdir())[:1]

    def mock_prose(_tdir: Path, _prompt: str) -> tuple[str, str]:
        return "I cannot generate a diff, sorry.", "mock-prose-v0"

    recs = em.evaluate_with_callable(
        tdirs, "mock-prose", "mock-test-only", mock_prose, repeats=1, is_genuine=False, pytest_exe=PYTEST_EXE
    )
    comp = em.compute_model_comparison(recs)
    assert comp["mock-prose"]["model_format_errors"] == 1
    assert comp["mock-prose"]["runner_errors"] == 0
    assert recs[0].regression_status == "MODEL_FORMAT_ERROR"
