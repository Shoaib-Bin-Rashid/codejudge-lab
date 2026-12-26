# Failure Analysis — py_23_constant_time_hmac_verify

## Defect in `candidates/flawed_subtle.py`
The comparison is `expected.startswith(token)`, so any non-empty prefix of the correct digest is accepted, and the type checks and the 64-character length check are missing. A caller who knows (or guesses) the first few hex characters of the digest passes verification.

## Exposing Input
```python
import hmac, hashlib
good = hmac.new(b'topsecret', b'{"event":"paid"}', hashlib.sha256).hexdigest()
verify_webhook_sig(b'topsecret', b'{"event":"paid"}', good[:8])
```
- Last line: reference `False`, flawed solution `True`.

## Failing Benchmark Tests
- `test_prefix_truncation_rejected`
- `test_non_bytes_rejected`
