# Failure Analysis — py_06_semver_constraint_solver

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Compares pre-release tokens as strings, causing `1.0.0-alpha.10 < 1.0.0-alpha.2`.
2. Implements `^0.2.3` as `<1.0.0` instead of `<0.3.0`, breaking SemVer zero-major breaking-change semantics.
3. Omits the pre-release guard, letting unstable `1.3.0-alpha.1` satisfy `^1.2.0`.
4. Accepts invalid leading zeros like `01.2.3`.

## Failing Benchmark Tests
- `test_numeric_prerelease_precedence`
- `test_leading_zeros_rejected`
- `test_caret_major_and_zero_major_rules`
- `test_prerelease_blocked_unless_explicitly_opted_in`
