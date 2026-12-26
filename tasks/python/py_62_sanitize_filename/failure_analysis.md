# Failure Analysis — py_62_sanitize_filename

## Defect in `candidates/flawed_subtle.py`
Only spaces are replaced. Path separators and `..` segments are kept, so the result can still name a file outside the intended directory, and a name such as `..` is returned instead of rejected.

## Exposing Input
- `safe_filename('../../etc/passwd')`: reference `'passwd'`, flawed solution `'../../etc/passwd'`.
- `safe_filename('..')`: reference raises `ValueError`, flawed solution `'..'`.

## Failing Benchmark Tests
- `test_traversal`
- `test_empty_rejected`
