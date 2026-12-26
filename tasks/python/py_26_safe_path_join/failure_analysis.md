# Failure Analysis — py_26_safe_path_join

## Defect in `candidates/flawed_subtle.py`
The path is normalised with `os.path.normpath` but never compared with `base`, so `..` segments walk out of the sandbox. Empty and NUL-containing paths are also accepted.

## Exposing Input
- `safe_join('/srv/app', '../outside')`: reference raises `ValueError`, flawed solution `'/srv/outside'`.

## Failing Benchmark Tests
- `test_traversal_rejected`
- `test_null_byte_rejected`
