# Failure Analysis — py_51_clamp_range

## Defect in `candidates/flawed_subtle.py`
The body is `max(lo, min(hi, x))` with no validation. A NaN input is not rejected (the comparison chain quietly returns one of the bounds) and inverted bounds return `lo` instead of raising.

## Exposing Input
- `clamp(float('nan'), 0, 10)`: reference raises `ValueError`, flawed solution `10`.
- `clamp(5, 10, 0)`: reference raises `ValueError`, flawed solution `10`.

## Failing Benchmark Tests
- `test_nan_rejected`
- `test_inverted_rejected`
