from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
dedupe_by = _mod.dedupe_by
def test_empty(): assert dedupe_by([]) == []
def test_unique(): assert dedupe_by([1, 2, 3]) == [1, 2, 3]
def test_scalars(): assert dedupe_by([1, 1, 2, 1]) == [1, 2]
def test_order(): assert dedupe_by(['b', 'a', 'b']) == ['b', 'a']
def test_keeps_first_obj(): assert dedupe_by([{'id':1,'v':'first'},{'id':1,'v':'second'}], lambda x: x['id']) == [{'id':1,'v':'first'}]
def test_case_key(): assert dedupe_by(['Foo', 'foo'], str.lower) == ['Foo']
