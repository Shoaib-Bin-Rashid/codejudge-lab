from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
canonical_query = _mod.canonical_query
def test_empty(): assert canonical_query({}) == ''
def test_single(): assert canonical_query({'a': '1'}) == 'a=1'
def test_alpha(): assert canonical_query({'a': '1', 'b': '2'}) == 'a=1&b=2'
def test_num(): assert canonical_query({'x': '42'}) == 'x=42'
def test_sorted(): assert canonical_query({'z': '1', 'a': '2'}) == 'a=2&z=1'
def test_escaped(): assert canonical_query({'q': 'a b&c'}) == 'q=a%20b%26c'
