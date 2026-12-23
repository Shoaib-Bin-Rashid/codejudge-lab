from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
keyset_page = _mod.keyset_page
ROWS = [{'id': 3}, {'id': 1}, {'id': 2}]
def test_first(): assert keyset_page(ROWS, None, 2) == ([{'id':1},{'id':2}], 2)
def test_empty(): assert keyset_page([], None, 2) == ([], None)
def test_all(): assert keyset_page(ROWS, None, 5)[0] == [{'id':1},{'id':2},{'id':3}]
def test_sorted(): assert [r['id'] for r in keyset_page(ROWS, None, 3)[0]] == [1, 2, 3]
def test_after_id_exclusive(): assert keyset_page(ROWS, 1, 2) == ([{'id':2},{'id':3}], None)
def test_exact_end_no_cursor(): assert keyset_page(ROWS, None, 3)[1] is None
