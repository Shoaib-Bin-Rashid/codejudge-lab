from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
BoundedQueue = _mod.BoundedQueue
def test_empty(): assert BoundedQueue(2).pop() is None
def test_fifo():
    q = BoundedQueue(3); q.push(1); q.push(2); assert q.pop() == 1
def test_items():
    q = BoundedQueue(3); q.push('a'); q.push('b'); assert q.items() == ['a', 'b']
def test_cap_one():
    q = BoundedQueue(1); q.push(5); assert q.pop() == 5
def test_drop_oldest():
    q = BoundedQueue(2); q.push(1); q.push(2); q.push(3); assert q.items() == [2, 3]
def test_bad_cap():
    with pytest.raises(ValueError): BoundedQueue(0)
