# Failure Analysis — py_32_json_depth_guard

## Defect in `candidates/flawed_subtle.py`
`max_depth` is ignored: the function is a plain `json.loads`, so documents of any nesting depth are accepted.

## Exposing Input
- `parse_json_bounded('{"a":{"b":{"c":1}}}', 2)`: reference raises `ValueError`, flawed solution `{'a': {'b': {'c': 1}}}`.

## Failing Benchmark Tests
- `test_deep_dict`
- `test_deep_list`
