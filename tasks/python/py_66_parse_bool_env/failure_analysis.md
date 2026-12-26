# Failure Analysis — py_66_parse_bool_env

## Defect in `candidates/flawed_subtle.py`
The value is passed to `bool()`, which is `True` for every non-empty string. `false`, `0`, `no` and `off` all enable the flag, and unknown values are accepted instead of raising.

## Exposing Input
- `parse_bool('false')`: reference `False`, flawed solution `True`.
- `parse_bool('maybe')`: reference raises `ValueError`, flawed solution `True`.

## Failing Benchmark Tests
- `test_false_str`
- `test_invalid`
