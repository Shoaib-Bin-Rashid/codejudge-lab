from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
is_balanced = _mod.is_balanced
def test_ok(): assert is_balanced('([{}])') is True
def test_empty(): assert is_balanced('') is True
def test_unclosed(): assert is_balanced('((') is False
def test_text(): assert is_balanced('a+(b*c)') is True
def test_wrong_order(): assert is_balanced(')(') is False
def test_interleaved(): assert is_balanced('([)]') is False
