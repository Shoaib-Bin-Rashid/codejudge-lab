from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
normalize_tags = _mod.normalize_tags
def test_empty(): assert normalize_tags([]) == []
def test_sorted(): assert normalize_tags(['b', 'a']) == ['a', 'b']
def test_dedup(): assert normalize_tags(['x', 'x']) == ['x']
def test_single(): assert normalize_tags(['ok']) == ['ok']
def test_case_trim(): assert normalize_tags([' Sec ', 'sec']) == ['sec']
def test_blank_dropped(): assert normalize_tags(['', '  ', 'qa']) == ['qa']
