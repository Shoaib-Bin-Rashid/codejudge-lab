# JWT Header Algorithm Whitelist Validator

## Task
Decode the header segment of a JWT and enforce an algorithm allow-list.

Use only the Python standard library and define exactly this interface:

```python
def validate_jwt_header(b64_header: str, allowed: set[str]) -> dict
```

## Requirements
- `b64_header` is the base64url encoding of a JSON object, with or without `=` padding. Decode it and parse the JSON.
- Read the `alg` field. Raise `ValueError` unless `alg` is a string that is a member of `allowed` (exact, case-sensitive match).
- Raise `ValueError` if `alg` equals `none` in any letter case (`none`, `None`, `NONE`).
- On success return the decoded header as a `dict`, including its other fields such as `typ`.
- If the input cannot be decoded or parsed, an exception must be raised (any exception type is accepted for this case).

## Examples
```python
import base64, json
enc = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
validate_jwt_header(enc({'alg': 'ES256', 'typ': 'JWT'}), {'ES256'})  # -> {'alg': 'ES256', 'typ': 'JWT'}
validate_jwt_header(enc({'alg': 'None'}), {'RS256'})  # raises ValueError
validate_jwt_header(enc({'alg': 'HS256'}), {'RS256'})  # raises ValueError
```
