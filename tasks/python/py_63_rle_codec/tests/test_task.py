from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
rle_encode = _mod.rle_encode
def test_empty(): assert rle_encode('') == []
def test_one(): assert rle_encode('a') == [('a', 1)]
def test_two(): assert rle_encode('aab') == [('a', 2), ('b', 1)]
def test_runs(): assert rle_encode('aaabbbcc') == [('a', 3), ('b', 3), ('c', 2)]
def test_alt(): assert rle_encode('aba') == [('a', 1), ('b', 1), ('a', 1)]
def test_len(): assert sum(n for _, n in rle_encode('xxxx')) == 4
