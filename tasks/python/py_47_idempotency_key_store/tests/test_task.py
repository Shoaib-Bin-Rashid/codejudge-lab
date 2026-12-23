from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
IdempotencyStore = _mod.IdempotencyStore
def test_first():
    s = IdempotencyStore()
    assert s.run('k1', {'a': 1}, lambda p: p['a'] + 1) == (2, False)
def test_replay():
    s = IdempotencyStore()
    c = [0]
    def fn(p): c[0] += 1; return 9
    s.run('k1', {'a': 1}, fn)
    assert s.run('k1', {'a': 1}, fn) == (9, True) and c[0] == 1
def test_distinct_keys():
    s = IdempotencyStore()
    assert s.run('k1', {'a': 1}, lambda p: 1) == (1, False)
    assert s.run('k2', {'a': 2}, lambda p: 2) == (2, False)
def test_dict_order_same():
    s = IdempotencyStore()
    s.run('k1', {'a': 1, 'b': 2}, lambda p: 5)
    assert s.run('k1', {'b': 2, 'a': 1}, lambda p: 6) == (5, True)
def test_payload_mismatch_raises():
    s = IdempotencyStore()
    s.run('k1', {'a': 1}, lambda p: 1)
    with pytest.raises(ValueError): s.run('k1', {'a': 999}, lambda p: 2)
def test_nested_mismatch():
    s = IdempotencyStore()
    s.run('k1', {'x': [1]}, lambda p: 1)
    with pytest.raises(ValueError): s.run('k1', {'x': [2]}, lambda p: 2)
