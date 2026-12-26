# Failure Analysis — py_60_flatten_dict

## Defect in `candidates/flawed_subtle.py`
The comprehension handles exactly two levels: top-level values that are not dicts are dropped from the result, and dicts nested deeper than one level are stored as values instead of being flattened.

## Exposing Input
- `flatten_dict({'x': 9})`: reference `{'x': 9}`, flawed solution `{}`.
- `flatten_dict({'a': {'b': {'c': 3}}})`: reference `{'a.b.c': 3}`, flawed solution `{'a.b': {'c': 3}}`.

## Failing Benchmark Tests
- `test_scalar_kept`
- `test_three_levels`
