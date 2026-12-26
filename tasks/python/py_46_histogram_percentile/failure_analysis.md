# Failure Analysis — py_46_histogram_percentile

## Defect in `candidates/flawed_subtle.py`
The index is `int(p / 100 * (n - 1))`, a floored linear position rather than the nearest rank `ceil(p / 100 * n)`, so some percentiles come out one element too low. An empty list raises `IndexError` instead of `ValueError`, and `p` is not range-checked.

## Exposing Input
- `percentile(list(range(1, 11)), 95)`: reference `10.0`, flawed solution `9.0`.
- `percentile([], 50)`: reference raises `ValueError`, flawed solution raises `IndexError`.

## Failing Benchmark Tests
- `test_empty_raises`
- `test_p95_of_10`
