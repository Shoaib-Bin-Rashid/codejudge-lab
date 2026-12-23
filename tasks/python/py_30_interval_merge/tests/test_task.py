from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
merge_intervals = _mod.merge_intervals
def test_empty(): assert merge_intervals([]) == []
def test_overlap(): assert merge_intervals([(1, 4), (2, 5)]) == [(1, 5)]
def test_disjoint(): assert merge_intervals([(5, 6), (1, 2)]) == [(1, 2), (5, 6)]
def test_nested(): assert merge_intervals([(1, 10), (3, 5)]) == [(1, 10)]
def test_adjacent(): assert merge_intervals([(1, 3), (3, 5)]) == [(1, 5)]
def test_inverted_rejected():
    with pytest.raises(ValueError): merge_intervals([(5, 1)])
