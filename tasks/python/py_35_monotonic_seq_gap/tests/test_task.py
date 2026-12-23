from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
find_gaps = _mod.find_gaps
def test_empty(): assert find_gaps([]) == []
def test_contiguous(): assert find_gaps([1, 2, 3]) == []
def test_single_gap(): assert find_gaps([1, 3, 4]) == [2]
def test_dups(): assert find_gaps([1, 1, 2]) == []
def test_multi_gap(): assert find_gaps([10, 13]) == [11, 12]
def test_unsorted_and_neg():
    assert find_gaps([5, 2, 3]) == [4]
    with pytest.raises(ValueError): find_gaps([-1, 1])
