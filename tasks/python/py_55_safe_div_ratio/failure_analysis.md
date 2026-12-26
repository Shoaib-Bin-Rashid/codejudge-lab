# Failure Analysis — py_55_safe_div_ratio

## Defect in `candidates/flawed_subtle.py`
Only a zero denominator is handled. NaN and infinite operands go straight into the division, so NaN propagates and `1 / inf` returns `0.0` instead of the caller's default.

## Exposing Input
- `safe_ratio(float('nan'), 2, -1.0)`: reference `-1.0`, flawed solution `nan`.
- `safe_ratio(1, float('inf'), -1.0)`: reference `-1.0`, flawed solution `0.0`.

## Failing Benchmark Tests
- `test_nan`
- `test_inf`
