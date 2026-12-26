"""Meta-tests verifying the CodeJudge-Lab evaluation harness and artifact integrity."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "runner"))

import compare_results  # noqa: E402
import evaluate  # noqa: E402
import generate_dashboard  # noqa: E402
import leak_check  # noqa: E402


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


def test_candidate_index_covers_200_candidates():
    text = (ROOT / "CANDIDATE_REVIEWS_INDEX.md").read_text(encoding="utf-8")
    assert "| 200 |" in text
    assert "UNEXPECTED" not in text
    assert "`100/100`" in text


def _failing_tests_listed(task_dir: Path) -> list[str]:
    text = (task_dir / "failure_analysis.md").read_text(encoding="utf-8")
    section = re.search(r"^## Failing Benchmark[^\n]*\n(.*?)(?=^## |\Z)", text, flags=re.S | re.M)
    assert section, f"No failing-test section in {task_dir}"
    return re.findall(r"^- `([^`]+)`", section.group(1), flags=re.M)


def test_failure_analyses_list_exactly_the_tests_that_fail():
    """Every failure_analysis.md must name the tests the flawed solution fails in results/summary.json."""
    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    failed = {r["task_id"]: r["failed_test_names"] for r in summary["results"] if r["variant"] == "flawed_subtle"}
    assert len(failed) == 100
    for _, tdir in evaluate.discover_tasks(None, None):
        assert failed[tdir.name], f"{tdir.name}: flawed solution fails no test"
        assert sorted(_failing_tests_listed(tdir)) == sorted(failed[tdir.name]), tdir.name


def test_failure_analyses_are_not_boilerplate():
    bodies: dict[str, str] = {}
    for _, tdir in evaluate.discover_tasks(None, None):
        text = (tdir / "failure_analysis.md").read_text(encoding="utf-8")
        body = "\n".join(text.splitlines()[1:]).strip()
        assert len(body) > 200, f"{tdir.name}: failure analysis is a stub"
        assert body not in bodies, f"{tdir.name} repeats the analysis of {bodies.get(body)}"
        bodies[body] = tdir.name


def test_leak_check_flags_defect_labels_in_code():
    assert leak_check.find_code_labels("x.py", "def f(a):\n    return a  # BUG: off by one\n")
    assert leak_check.find_code_labels("x.py", '"""Subtly flawed candidate."""\n')
    assert leak_check.find_code_labels("x.py", "# FIXME: bug here\nx = 1\n")
    assert leak_check.find_code_labels("x.hpp", "int f() { return 1; } // Subtle bug 2: wrong wrap-around\n")
    assert leak_check.find_code_labels("x.ts", "/* intentionally vulnerable */\nexport const a = 1;\n")
    # Ordinary comments and string literals are not labels.
    assert not leak_check.find_code_labels("x.py", "# Kahn's algorithm with a heap\nmsg = 'debug # BUG report id'\n")
    assert not leak_check.find_code_labels("x.hpp", "} // namespace money\n")


def test_leak_check_flags_answer_references_in_statements():
    assert leak_check.find_statement_leaks("problem.md", "See solutions/reference.patch for the fix.")
    assert leak_check.find_statement_leaks("problem.md", "Compare with plausible_wrong.")
    assert leak_check.find_statement_leaks("problem.md", "    return a  # BUG: here")
    assert not leak_check.find_statement_leaks("problem.md", "The function must raise ValueError on NaN.")


def test_leak_check_fails_on_labelled_fixture_and_candidate(tmp_path: Path):
    fixture = tmp_path / "repo_regression" / "reg_x"
    (fixture / "baseline" / "pkg").mkdir(parents=True)
    (fixture / "problem.md").write_text("Fix the rounding issue.\n", encoding="utf-8")
    (fixture / "acceptance_criteria.md").write_text("Totals are conserved.\n", encoding="utf-8")
    (fixture / "baseline" / "pkg" / "m.py").write_text("def f():\n    return 1  # BUG: drops remainder\n", encoding="utf-8")
    task = tmp_path / "python" / "py_x"
    (task / "candidates").mkdir(parents=True)
    (task / "problem.md").write_text("Implement f.\n", encoding="utf-8")
    (task / "candidates" / "flawed_subtle.py").write_text("def f():\n    # Subtle bug: wrong\n    return 1\n", encoding="utf-8")
    problems = leak_check.scan_all(tmp_path)
    assert len(problems) == 2
    # Removing the labels clears the check.
    (fixture / "baseline" / "pkg" / "m.py").write_text("def f():\n    return 1\n", encoding="utf-8")
    (task / "candidates" / "flawed_subtle.py").write_text("def f():\n    return 1\n", encoding="utf-8")
    assert leak_check.scan_all(tmp_path) == []


def test_repository_has_no_defect_labels_in_solver_visible_files():
    assert leak_check.scan_all() == []


def test_fixture_control_run_results():
    data = json.loads((ROOT / "results" / "repo_regression_30_3x.json").read_text(encoding="utf-8"))
    assert data["total_tasks"] == 30
    assert data["total_isolated_runs"] == 360
    assert data["tasks_passed"] == 30
    assert data["false_rejections"] == "0/60"
    assert data["false_passes"] == "0/60"
    assert data["runner_errors"] == 0
    by_variant = data["variant_breakdown_all_repeats"]
    for v in ("reference", "valid_alt"):
        assert by_variant[v]["runs"] == 90 and by_variant[v]["regression_tests_passed"] == 90
    for v in ("baseline", "plausible_wrong"):
        assert by_variant[v]["runs"] == 90 and by_variant[v]["regression_tests_passed"] == 0


def test_compare_results_detects_changed_outcome(tmp_path: Path):
    committed = ROOT / "results" / "summary.json"
    assert compare_results.compare(committed, committed) == ([], [])
    data = json.loads(committed.read_text(encoding="utf-8"))
    row = next(r for r in data["results"] if r["language"] == "python" and r["variant"] == "flawed_subtle")
    row["actual_pass"] = True
    changed = tmp_path / "changed.json"
    changed.write_text(json.dumps(data), encoding="utf-8")
    errors, _ = compare_results.compare(committed, changed)
    assert len(errors) == 1
