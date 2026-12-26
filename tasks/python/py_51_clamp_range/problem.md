# Strict Numeric Clamp with NaN Rejection

## Task
Clamp a number to the closed range `[lo, hi]`.

Use only the Python standard library and define exactly this interface:

```python
def clamp(x: float, lo: float, hi: float) -> float
```

## Requirements
- Return `lo` if `x < lo`, `hi` if `x > hi`, otherwise `x`. `lo == hi` is a valid range.
- If any of `x`, `lo`, `hi` is NaN, raise `ValueError`.
- If `lo > hi` (inverted bounds), raise `ValueError`.

## Examples
```python
clamp(5, 0, 10)  # -> 5
clamp(-2, 0, 10)  # -> 0
clamp(20, 0, 10)  # -> 10
clamp(float('nan'), 0, 10)  # raises ValueError
clamp(5, 10, 0)  # raises ValueError
```
