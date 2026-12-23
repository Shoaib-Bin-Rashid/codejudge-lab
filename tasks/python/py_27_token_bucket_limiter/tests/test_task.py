from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
TokenBucket = _mod.TokenBucket
def test_initial_burst():
    tb = TokenBucket(2, 1)
    assert tb.allow(0) and tb.allow(0) and not tb.allow(0)
def test_refill():
    tb = TokenBucket(2, 1)
    assert tb.allow(0) and tb.allow(0) and tb.allow(1.0)
def test_cost_two():
    tb = TokenBucket(3, 1)
    assert tb.allow(0, 2) and not tb.allow(0, 2)
def test_zero_cost():
    tb = TokenBucket(1, 0)
    assert tb.allow(0, 0) and tb.allow(0, 1)
def test_capacity_capped():
    tb = TokenBucket(2, 10)
    assert tb.allow(100) and tb.allow(100) and not tb.allow(100)
def test_clock_regression_rejected():
    tb = TokenBucket(2, 1)
    tb.allow(5.0)
    with pytest.raises(ValueError): tb.allow(4.0)
