# Failure Analysis — py_61_parse_range_header

## Defect in `candidates/flawed_subtle.py`
The two numbers are converted and returned as they are. A suffix range (`bytes=-10`) fails with an unrelated error from `int('')`, the end is not clamped to `total - 1`, and unsatisfiable ranges such as `bytes=50-10` are returned instead of rejected.

## Exposing Input
- `parse_range('bytes=5-999', 10)`: reference `(5, 9)`, flawed solution `(5, 999)`.
- `parse_range('bytes=50-10', 100)`: reference raises `ValueError`, flawed solution `(50, 10)`.

## Failing Benchmark Tests
- `test_clamp`
- `test_suffix`
- `test_unsat`
