# Exact Fixed-Window Simple Moving Average

## Task
Compute the simple moving average over a fixed window of `w` values.

Use only the Python standard library and define exactly this interface:

```python
def sma(vals: list[float], w: int) -> list[float]
```

## Requirements
- `w <= 0` raises `ValueError`.
- If `len(vals) < w`, return `[]`.
- Otherwise return `len(vals) - w + 1` averages: element `i` is the mean of `vals[i : i + w]`, for every window including the last one that ends at the final value.
- Each average is rounded to 6 decimal places.

## Examples
```python
sma([2, 4, 6], 2)  # -> [3.0, 5.0]
sma([1, 2, 3], 3)  # -> [2.0]
sma([1], 2)  # -> []
sma([1, 2], 0)  # raises ValueError
```
