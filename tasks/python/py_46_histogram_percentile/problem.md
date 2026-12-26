# Nearest-Rank Percentile Calculator

## Task
Compute a percentile with the nearest-rank method.

Use only the Python standard library and define exactly this interface:

```python
def percentile(vals: list[float], p: float) -> float
```

## Requirements
- Sort the values ascending (the input may be unsorted). Let `n = len(vals)`.
- For `p == 0` return the smallest value. Otherwise the rank is `ceil(p / 100 * n)` and the result is the value at that 1-based rank. No interpolation between values.
- Return the result as a `float`.
- Raise `ValueError` if `vals` is empty or `p` is outside `[0, 100]`.

## Examples
```python
percentile([30, 10, 20], 50)  # -> 20.0
percentile(list(range(1, 21)), 95)  # -> 19.0
percentile(list(range(1, 11)), 95)  # -> 10.0
percentile([10, 20, 30], 0)  # -> 10.0
percentile([], 50)  # raises ValueError
```
