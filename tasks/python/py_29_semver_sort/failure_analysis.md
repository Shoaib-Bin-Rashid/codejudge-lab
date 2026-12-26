# Failure Analysis — py_29_semver_sort

## Defect in `candidates/flawed_subtle.py`
Everything after `-` is discarded before comparing, so a prerelease compares equal to its release, and components are converted with `int()` without validation, so leading zeros such as `01.0.0` are accepted.

## Exposing Input
- `compare_semver('1.0.0-alpha', '1.0.0')`: reference `-1`, flawed solution `0`.
- `compare_semver('01.0.0', '1.0.0')`: reference raises `ValueError`, flawed solution `0`.

## Failing Benchmark Tests
- `test_invalid`
- `test_prerelease_lower`
- `test_prerelease_numeric`
