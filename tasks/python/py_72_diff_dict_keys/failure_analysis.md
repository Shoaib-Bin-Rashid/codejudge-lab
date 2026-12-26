# Failure Analysis — py_72_diff_dict_keys

## Defect in `candidates/flawed_subtle.py`
`changed` is hard-coded to an empty set, so a key whose value differs between the two dicts is never reported.

## Exposing Input
- `dict_diff({'a': 1}, {'a': 2})`: reference `{'added': set(), 'removed': set(), 'changed': {'a'}}`, flawed solution `{'added': set(), 'removed': set(), 'changed': set()}`.

## Failing Benchmark Tests
- `test_changed`
- `test_falsy_changed`
