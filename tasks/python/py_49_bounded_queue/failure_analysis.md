# Failure Analysis — py_49_bounded_queue

## Defect in `candidates/flawed_subtle.py`
When the queue is full, `push` does nothing: the newest item is dropped and the oldest is kept, which is the opposite of the required drop-oldest policy. The capacity is also not validated.

## Exposing Input
```python
q = BoundedQueue(2)
q.push(1)
q.push(2)
q.push(3)
q.items()
```
- Last line: reference `[2, 3]`, flawed solution `[1, 2]`.
- `BoundedQueue(0).items()`: reference raises `ValueError`, flawed solution `[]`.

## Failing Benchmark Tests
- `test_drop_oldest`
- `test_bad_cap`
