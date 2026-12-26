# Failure Analysis — py_48_safe_yaml_scalar

## Defect in `candidates/flawed_subtle.py`
Only the exact lower-case strings `true` and `false` are recognised and there is no null handling at all, so `True`, `NULL` and `~` come back as plain strings.

## Exposing Input
- `parse_scalar('~')`: reference `None`, flawed solution `'~'`.
- `parse_scalar('True')`: reference `True`, flawed solution `'True'`.

## Failing Benchmark Tests
- `test_null`
- `test_case_bool`
