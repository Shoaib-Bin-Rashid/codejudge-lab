import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
apply_unified_patch = mod.apply_unified_patch


def test_single_hunk_replace():
    orig = ["a", "b", "c", "d"]
    hunks = [{"old_start": 2, "lines": [" b", "-c", "+C_NEW", " d"]}]
    assert apply_unified_patch(orig, hunks) == ["a", "b", "C_NEW", "d"]


def test_multi_hunk_offset_shift_handled():
    orig = ["l1", "l2", "l3", "l4", "l5", "l6"]
    hunks = [
        {"old_start": 1, "lines": [" l1", "+inserted_a", "+inserted_b", " l2"]},
        {"old_start": 5, "lines": ["-l5", "+L5_UPDATED", " l6"]},
    ]
    assert apply_unified_patch(orig, hunks) == ["l1", "inserted_a", "inserted_b", "l2", "l3", "l4", "L5_UPDATED", "l6"]


def test_context_mismatch_rejected():
    orig = ["a", "b", "c"]
    hunks = [{"old_start": 1, "lines": [" WRONG_CONTEXT", "-b", "+B"]}]
    with pytest.raises(ValueError):
        apply_unified_patch(orig, hunks)


def test_atomic_rollback_does_not_mutate_original_on_second_hunk_failure():
    orig = ["a", "b", "c", "d"]
    snapshot = list(orig)
    hunks = [
        {"old_start": 1, "lines": ["-a", "+A"]},
        {"old_start": 3, "lines": ["-WRONG", "+X"]},
    ]
    with pytest.raises(ValueError):
        apply_unified_patch(orig, hunks)
    assert orig == snapshot


def test_overlapping_hunks_rejected():
    orig = ["1", "2", "3", "4"]
    hunks = [
        {"old_start": 1, "lines": [" 1", " 2", " 3"]},
        {"old_start": 2, "lines": ["-2", "+TWO"]},
    ]
    with pytest.raises(ValueError):
        apply_unified_patch(orig, hunks)


def test_insert_into_empty_file():
    assert apply_unified_patch([], [{"old_start": 0, "lines": ["+first", "+second"]}]) == ["first", "second"]


def test_delete_all_lines():
    assert apply_unified_patch(["x", "y"], [{"old_start": 1, "lines": ["-x", "-y"]}]) == []


def test_invalid_line_prefix_raises():
    with pytest.raises(ValueError):
        apply_unified_patch(["a"], [{"old_start": 1, "lines": ["?a"]}])
