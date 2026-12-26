"""Meta-tests verifying the CodeJudge-Lab evaluation harness and artifact integrity."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "runner"))

import evaluate  # noqa: E402
import generate_dashboard  # noqa: E402


def test_discover_all_100_tasks():
    tasks = evaluate.discover_tasks(None, None)
    assert len(tasks) == 100
    by_lang = {"python": 0, "cpp": 0, "typescript": 0}
    for lang, _ in tasks:
        by_lang[lang] += 1
    assert by_lang == {"python": 72, "cpp": 15, "typescript": 13}


def test_every_task_has_complete_artifacts():
    for lang, tdir in evaluate.discover_tasks(None, None):
        assert (tdir / "problem.md").is_file(), f"Missing problem.md in {tdir}"
        assert (tdir / "rubric.md").is_file(), f"Missing rubric.md in {tdir}"
        assert (tdir / "failure_analysis.md").is_file(), f"Missing failure_analysis.md in {tdir}"
        rubric_txt = (tdir / "rubric.md").read_text(encoding="utf-8")
        assert "| Criterion |" in rubric_txt, f"Unstructured rubric in {tdir}"
        fa_txt = (tdir / "failure_analysis.md").read_text(encoding="utf-8")
        assert "## Failing Benchmark" in fa_txt, f"Incomplete failure analysis in {tdir}"
        assert lang in ("python", "cpp", "typescript")


def test_parse_pytest_counts_variants():
    assert evaluate.parse_pytest_counts("8 passed in 0.04s") == (8, 0)
    assert evaluate.parse_pytest_counts("2 failed, 6 passed in 0.06s") == (6, 2)
    assert evaluate.parse_pytest_counts("1 error in 0.02s") == (0, 1)


def test_summary_json_invariants():
    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    assert summary["total_tasks"] == 100
    assert summary["total_runs"] == 300
    assert summary["invariants_passed"] == 300
    assert summary["total_reference_tests"] >= 700


def test_dashboard_html_generation_contains_all_tasks():
    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    rendered = generate_dashboard.build_html(summary)
    assert "<!DOCTYPE html>" in rendered
    assert "py_22_oauth_pkce_verifier" in rendered
    assert "cpp_15_monotonic_percentile_tracker" in rendered
    assert "ts_13_optimistic_concurrency_ledger" in rendered


def test_candidate_reviews_index_covers_100_candidates():
    text = (ROOT / "CANDIDATE_REVIEWS_INDEX.md").read_text(encoding="utf-8")
    assert "| 100 |" in text
    assert "**APPROVE**" in text
    assert "**REJECT**" in text
