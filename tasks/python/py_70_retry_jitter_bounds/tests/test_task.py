from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
jitter_range = _mod.jitter_range
def test_zero(): assert jitter_range(100, 0.0) == (100, 100)
def test_ten(): assert jitter_range(100, 0.1) == (90, 110)
def test_full(): assert jitter_range(100, 1.0) == (0, 200)
def test_zbase(): assert jitter_range(0, 0.5) == (0, 0)
def test_pct_oob():
    with pytest.raises(ValueError): jitter_range(100, 1.5)
def test_neg_base():
    with pytest.raises(ValueError): jitter_range(-10, 0.1)
