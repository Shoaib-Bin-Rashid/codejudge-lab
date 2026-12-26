# Semantic Version Comparator

## Task
Compare two Semantic Versioning 2.0.0 strings. Return `-1` if `a` has lower precedence than `b`, `1` if higher, `0` if equal.

Use only the Python standard library and define exactly this interface:

```python
def compare_semver(a: str, b: str) -> int
```

## Requirements
- A version is `MAJOR.MINOR.PATCH`, optionally followed by `-PRERELEASE` (dot-separated identifiers) and then optionally `+BUILD`.
- `MAJOR`, `MINOR` and `PATCH` are decimal numbers without leading zeros. A version that does not have exactly three such numbers (for example `01.0.0`) raises `ValueError`.
- Compare `MAJOR`, `MINOR`, `PATCH` numerically, in that order.
- With equal cores, a version that has a prerelease is lower than one without (`1.0.0-alpha` < `1.0.0`).
- Two prereleases are compared identifier by identifier: two numeric identifiers numerically; a numeric identifier is lower than a non-numeric one; two non-numeric identifiers by ASCII order. If all shared identifiers are equal, the version with fewer identifiers is lower.
- Build metadata is ignored (`1.0.0+build1` equals `1.0.0+build2`).

## Examples
```python
compare_semver('1.2.3', '1.2.4')  # -> -1
compare_semver('1.0.0-alpha', '1.0.0')  # -> -1
compare_semver('1.0.0-1', '1.0.0-alpha')  # -> -1
compare_semver('1.0.0+build1', '1.0.0+build2')  # -> 0
compare_semver('01.0.0', '1.0.0')  # raises ValueError
```
