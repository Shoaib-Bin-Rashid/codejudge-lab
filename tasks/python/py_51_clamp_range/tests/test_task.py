from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import math, pytest
clamp = _mod.clamp
def test_mid(): assert clamp(5, 0, 10) == 5
def test_lo(): assert clamp(-2, 0, 10) == 0
def test_hi(): assert clamp(20, 0, 10) == 10
def test_eq(): assert clamp(3, 3, 3) == 3
def test_nan_rejected():
    with pytest.raises(ValueError): clamp(float('nan'), 0, 10)
def test_inverted_rejected():
    with pytest.raises(ValueError): clamp(5, 10, 0)
