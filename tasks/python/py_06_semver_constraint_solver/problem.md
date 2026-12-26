# Task py_06: SemVer 2.0.0 Comparator & Range Evaluator

## Problem Statement
Implement:
1. `parse_semver(version: str) -> tuple[int, int, int, tuple[int | str, ...]]`:
   - Parses `MAJOR.MINOR.PATCH[-PRERELEASE][+BUILD]`.
   - Returns `(major, minor, patch, prerelease)`. `prerelease` is a tuple of the dot-separated pre-release identifiers,
     all-digit identifiers as `int` and the others as `str`; it is `()` for a release version.
   - Build metadata (`+...`) is ignored for precedence and is not part of the returned tuple.
   - Any string that is not a valid SemVer 2.0.0 version (e.g. `1.2`, `v1.2.3`) raises `ValueError`.
   - Leading zeros on numeric core components or numeric pre-release identifiers (e.g. `01.2.3`, `1.0.0-01`) MUST raise `ValueError`.
2. `compare_semver(a: str, b: str) -> int`: returns `-1`, `0`, or `1` per SemVer 2.0.0 Section 11:
   - A release version (`1.0.0`) has HIGHER precedence than any pre-release (`1.0.0-rc.1`).
   - Pre-release dot-identifiers are compared left-to-right: numeric < alphanumeric; numeric compared numerically (`alpha.2 < alpha.10`); larger field set > smaller if prefix matches.
3. `satisfies(version: str, constraint: str) -> bool`:
   - Supports space-separated AND clauses (`>=1.2.0 <2.0.0`), `=`, `>=`, `<=`, `>`, `<`, `^` (caret), `~` (tilde).
     Each clause is an operator immediately followed by a version; a clause with no operator (`1.0.0`) means `=`.
     Comparisons use `compare_semver` precedence, and the result is a `bool`.
   - Caret `^`: `^1.2.3` => `>=1.2.3 <2.0.0`; `^0.2.3` => `>=0.2.3 <0.3.0`; `^0.0.3` => `>=0.0.3 <0.0.4`.
   - Tilde `~`: `~1.2.3` => `>=1.2.3 <1.3.0`.
   - **Pre-release Guard:** A pre-release `version` MUST NOT satisfy a range unless at least one comparator in the constraint explicitly specifies a pre-release on the exact same `(major, minor, patch)` tuple.

## Examples
```python
parse_semver("1.2.3-rc.1+build.5")                    # (1, 2, 3, ("rc", 1))
compare_semver("1.0.0-alpha", "1.0.0-alpha.1")        # -1
compare_semver("1.2.3+build.1", "1.2.3+build.999")    # 0
satisfies("0.2.9", "^0.2.3")                          # True
satisfies("1.0.1", "1.0.0")                           # False
satisfies("1.2.0-beta.2", ">=1.2.0-beta.1 <2.0.0")    # True
satisfies("1.3.0-beta.1", ">=1.2.0-beta.1 <2.0.0")    # False (no comparator has a pre-release on 1.3.0)
```
