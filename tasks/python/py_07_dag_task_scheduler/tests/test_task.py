import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
schedule_tasks = mod.schedule_tasks


def test_simple_chain_and_waves():
    res = schedule_tasks({"a": [], "b": ["a"], "c": ["b"]})
    assert res["order"] == ["a", "b", "c"]
    assert res["waves"] == [["a"], ["b"], ["c"]]


def test_duplicate_dependencies_handled_cleanly():
    res = schedule_tasks({"a": [], "b": ["a", "a"]})
    assert res["order"] == ["a", "b"]
    assert res["waves"] == [["a"], ["b"]]


def test_newly_unblocked_high_priority_preempts_queued_low_priority():
    # a (prio 10) and low (prio 1) start ready; a unblocks urgent (prio 100)
    # After running a, urgent MUST run before low!
    tasks = {"a": [], "low": [], "urgent": ["a"]}
    prios = {"a": 10, "low": 1, "urgent": 100}
    res = schedule_tasks(tasks, prios)
    assert res["order"] == ["a", "urgent", "low"]
    assert res["waves"] == [["a", "low"], ["urgent"]]


def test_lexicographic_tie_breaking():
    res = schedule_tasks({"z": [], "a": [], "m": []})
    assert res["order"] == ["a", "m", "z"]
    assert res["waves"] == [["a", "m", "z"]]


def test_diamond_graph_waves():
    tasks = {"init": [], "lint": ["init"], "test": ["init"], "deploy": ["lint", "test"]}
    res = schedule_tasks(tasks, {"test": 5, "lint": 1})
    assert res["waves"] == [["init"], ["test", "lint"], ["deploy"]]
    assert res["order"] == ["init", "test", "lint", "deploy"]


def test_cycle_raises_value_error():
    with pytest.raises(ValueError):
        schedule_tasks({"a": ["b"], "b": ["a"]})


def test_self_dependency_raises():
    with pytest.raises(ValueError):
        schedule_tasks({"a": ["a"]})


def test_missing_dependency_raises():
    with pytest.raises(ValueError):
        schedule_tasks({"a": ["ghost"]})
