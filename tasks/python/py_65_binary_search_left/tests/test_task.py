from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
lower_bound = _mod.lower_bound
def test_empty(): assert lower_bound([], 5) == 0
def test_hit(): assert lower_bound([1,3,5], 3) == 1
def test_miss_mid(): assert lower_bound([1,3,5], 4) == 2
def test_end(): assert lower_bound([1,3,5], 9) == 3
def test_leftmost_dup(): assert lower_bound([1,2,2,2,3], 2) == 1
def test_before_start(): assert lower_bound([10,20], 1) == 0
