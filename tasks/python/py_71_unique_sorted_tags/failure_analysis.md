# Failure Analysis — py_71_unique_sorted_tags

## Defect in `candidates/flawed_subtle.py`
The body is `sorted(set(tags))`. Tags are neither stripped nor lower-cased, so ` Sec ` and `sec` remain two entries, and empty or blank tags are kept.

## Exposing Input
- `normalize_tags([' Sec ', 'sec'])`: reference `['sec']`, flawed solution `[' Sec ', 'sec']`.
- `normalize_tags(['', '  ', 'qa'])`: reference `['qa']`, flawed solution `['', '  ', 'qa']`.

## Failing Benchmark Tests
- `test_case_trim`
- `test_blank_dropped`
