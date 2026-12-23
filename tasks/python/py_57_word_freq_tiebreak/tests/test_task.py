from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
top_k_words = _mod.top_k_words
def test_basic(): assert top_k_words('a b a', 1) == [('a', 2)]
def test_empty(): assert top_k_words('', 3) == []
def test_zero(): assert top_k_words('a b', 0) == []
def test_case(): assert top_k_words('Go go', 1) == [('go', 2)]
def test_punct(): assert top_k_words('hi, hi!', 1) == [('hi', 2)]
def test_tie_alpha(): assert top_k_words('z a z a', 2) == [('a', 2), ('z', 2)]
