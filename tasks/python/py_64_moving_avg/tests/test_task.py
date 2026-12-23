from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
sma = _mod.sma
def test_empty(): assert sma([], 2) == []
def test_short(): assert sma([1], 2) == []
def test_len(): assert len(sma([1,2,3,4], 2)) == 3
def test_vals(): assert sma([2,4,6], 2) == [3.0, 5.0]
def test_exact_window(): assert sma([1,2,3], 3) == [2.0]
def test_bad_w():
    with pytest.raises(ValueError): sma([1,2], 0)
