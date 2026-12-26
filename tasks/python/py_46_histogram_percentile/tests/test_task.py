from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
percentile = _mod.percentile
def test_p0(): assert percentile([10, 20, 30], 0) == 10.0
def test_p100(): assert percentile([10, 20, 30], 100) == 30.0
def test_p50(): assert percentile([10, 20, 30], 50) == 20.0
def test_unsorted(): assert percentile([30, 10, 20], 50) == 20.0
def test_p95_20(): assert percentile(list(range(1, 21)), 95) == 19.0
def test_empty_raises():
    with pytest.raises(ValueError): percentile([], 50)
def test_p95_of_10(): assert percentile(list(range(1, 11)), 95) == 10.0
