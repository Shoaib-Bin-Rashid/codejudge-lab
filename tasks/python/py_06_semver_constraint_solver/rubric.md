# Grading Rubric — py_06_semver_constraint_solver (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| SemVer 2.0.0 numeric pre-release order | 25 | Numeric identifiers compared as ints (`2 < 10`) and rank below alphanumeric |
| Zero-major caret semantics (`^0.x`, `^0.0.x`) | 25 | Correctly constrains `^0.2.3` to `<0.3.0` and `^0.0.3` to `<0.0.4` |
| Pre-release opt-in guard | 25 | Pre-release versions never silently match non-prerelease ranges |
| Strict leading-zero rejection | 15 | Rejects `01.2.3` and `1.0.0-01` |
| Build metadata & compound clauses | 10 | Ignores `+build` in precedence; evaluates multi-clause AND ranges |
