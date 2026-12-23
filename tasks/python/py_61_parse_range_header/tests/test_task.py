from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
parse_range = _mod.parse_range
def test_mid(): assert parse_range('bytes=0-9', 100) == (0, 9)
def test_open(): assert parse_range('bytes=50-', 100) == (50, 99)
def test_one(): assert parse_range('bytes=5-5', 10) == (5, 5)
def test_clamp(): assert parse_range('bytes=5-999', 10) == (5, 9)
def test_suffix(): assert parse_range('bytes=-10', 100) == (90, 99)
def test_unsat():
    with pytest.raises(ValueError): parse_range('bytes=50-10', 100)
