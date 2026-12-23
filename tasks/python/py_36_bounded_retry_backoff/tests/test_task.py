from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
backoff_ms = _mod.backoff_ms
def test_a0(): assert backoff_ms(0) == 100
def test_a1(): assert backoff_ms(1) == 200
def test_a2(): assert backoff_ms(2) == 400
def test_custom_base(): assert backoff_ms(1, 50, 500) == 100
def test_capped(): assert backoff_ms(100, 100, 5000) == 5000
def test_neg_rejected():
    with pytest.raises(ValueError): backoff_ms(-1)
