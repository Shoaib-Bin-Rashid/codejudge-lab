# Deterministic Exponential Backoff Calculator

## Task
Compute the delay before retry number `attempt` (0-based) using exponential backoff with an upper limit.

Use only the Python standard library and define exactly this interface:

```python
def backoff_ms(attempt: int, base_ms: int = 100, cap_ms: int = 5000) -> int
```

## Requirements
- Return `min(cap_ms, base_ms * 2 ** attempt)` as an `int`.
- The result never exceeds `cap_ms`, also for large attempts such as 100.
- Raise `ValueError` if `attempt < 0`, `base_ms <= 0` or `cap_ms < base_ms`.

## Examples
```python
backoff_ms(0)  # -> 100
backoff_ms(2)  # -> 400
backoff_ms(1, 50, 500)  # -> 100
backoff_ms(100, 100, 5000)  # -> 5000
backoff_ms(-1)  # raises ValueError
```
