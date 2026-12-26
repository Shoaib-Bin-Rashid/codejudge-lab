# Failure Analysis — py_52_norm_header_keys

## Defect in `candidates/flawed_subtle.py`
The lookup is `headers.get(name)`, an exact string match. A header stored as `Content-Type` is not found when requested as `content-type`, and names with surrounding whitespace never match.

## Exposing Input
- `get_header({'Content-Type': 'json'}, 'content-type')`: reference `'json'`, flawed solution `None`.
- `get_header({'X-Key ': 'v'}, ' x-key')`: reference `'v'`, flawed solution `None`.

## Failing Benchmark Tests
- `test_case_fold`
- `test_trim`
