# Bounded FIFO Queue with Drop-Oldest Policy

## Task
Implement a first-in first-out queue that holds at most `cap` items and discards the oldest item when full.

Use only the Python standard library and define exactly this interface:

```python
class BoundedQueue:
    def __init__(self, cap: int) -> None: ...
    def push(self, x) -> None: ...
    def pop(self): ...
    def items(self) -> list: ...
```

## Requirements
- `cap <= 0` raises `ValueError`.
- `push(x)` appends `x` at the tail. If the queue already holds `cap` items, the oldest item (the head) is discarded first, so the new item is always stored.
- `pop()` removes and returns the oldest item, or returns `None` when the queue is empty.
- `items()` returns a list of the current items from oldest to newest.

## Examples
```python
q = BoundedQueue(2)
q.push(1)
q.push(2)
q.push(3)
q.items()  # -> [2, 3]
q.pop()  # -> 2
BoundedQueue(0)  # raises ValueError
```
