from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
safe_ratio = _mod.safe_ratio
def test_ok(): assert safe_ratio(10, 4) == 2.5
def test_zero(): assert safe_ratio(10, 0, -1.0) == -1.0
def test_neg(): assert safe_ratio(-6, 3) == -2.0
def test_zero_num(): assert safe_ratio(0, 5) == 0.0
def test_nan(): assert safe_ratio(float('nan'), 2, -1.0) == -1.0
def test_inf(): assert safe_ratio(1, float('inf'), -1.0) == -1.0
