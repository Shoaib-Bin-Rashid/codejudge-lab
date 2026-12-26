# Failure Analysis — py_44_jwt_alg_none_guard

## Defect in `candidates/flawed_subtle.py`
Only the exact lower-case string `none` is rejected and `allowed` is never consulted. `None`/`NONE` pass, and so does any algorithm outside the allow-list (for example `HS256` when only `RS256` is allowed), which is the algorithm-confusion case.

## Exposing Input
```python
import base64, json
enc = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
validate_jwt_header(enc({'alg': 'HS256'}), {'RS256'})
```
- Last line: reference raises `ValueError`, flawed solution `{'alg': 'HS256'}`.
```python
import base64, json
enc = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
validate_jwt_header(enc({'alg': 'None'}), {'RS256'})
```
- Last line: reference raises `ValueError`, flawed solution `{'alg': 'None'}`.

## Failing Benchmark Tests
- `test_alg_None_case`
- `test_alg_confusion`
