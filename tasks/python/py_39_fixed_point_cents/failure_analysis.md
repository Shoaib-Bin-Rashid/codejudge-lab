# Failure Analysis — py_39_fixed_point_cents

## Defect in `candidates/flawed_subtle.py`
The amount is converted with `int(float(raw) * 100)`. `float('19.99') * 100` is `1998.9999999999998`, which truncates to 1998, and amounts with more than two decimals are truncated instead of rejected.

## Exposing Input
- `dollars_to_cents('19.99')`: reference `1999`, flawed solution `1998`.
- `dollars_to_cents('1.234')`: reference raises `ValueError`, flawed solution `123`.

## Failing Benchmark Tests
- `test_float_trap`
- `test_subcent_rejected`
