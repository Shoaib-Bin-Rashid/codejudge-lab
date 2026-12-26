# Bounded Deterministic Jitter Window

## Task
Return the lowest and highest delay that jitter of `pct` (a fraction between 0 and 1) can produce around `base_ms`.

Use only the Python standard library and define exactly this interface:

```python
def jitter_range(base_ms: int, pct: float) -> tuple[int, int]
```

## Requirements
- Raise `ValueError` if `base_ms < 0` or if `pct` is outside `[0.0, 1.0]`.
- Let `delta = int(base_ms * pct)` (truncated toward zero).
- Return the tuple `(base_ms - delta, base_ms + delta)`.

## Examples
```python
jitter_range(100, 0.1)  # -> (90, 110)
jitter_range(100, 1.0)  # -> (0, 200)
jitter_range(0, 0.5)  # -> (0, 0)
jitter_range(100, 1.5)  # raises ValueError
jitter_range(-10, 0.1)  # raises ValueError
```
