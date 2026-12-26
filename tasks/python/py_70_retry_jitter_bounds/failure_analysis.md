# Failure Analysis — py_70_retry_jitter_bounds

## Defect in `candidates/flawed_subtle.py`
The arithmetic is right but the arguments are never validated. A `pct` above 1 yields a negative lower bound, and a negative `base_ms` yields a negative window, where an error is required.

## Exposing Input
- `jitter_range(100, 1.5)`: reference raises `ValueError`, flawed solution `(-50, 250)`.
- `jitter_range(-10, 0.1)`: reference raises `ValueError`, flawed solution `(-9, -11)`.

## Failing Benchmark Tests
- `test_pct_oob`
- `test_neg_base`
