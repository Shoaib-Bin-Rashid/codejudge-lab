# Failure Analysis — py_47_idempotency_key_store

## Defect in `candidates/flawed_subtle.py`
Only the key is stored, not the payload. A second request that reuses a key with a different payload is answered with the first request's result (`replayed=True`) instead of being rejected as a conflict.

## Exposing Input
```python
s = IdempotencyStore()
s.run('k1', {'a': 1}, lambda p: 1)
s.run('k1', {'a': 999}, lambda p: 2)
```
- Last line: reference raises `ValueError`, flawed solution `(1, True)`.

## Failing Benchmark Tests
- `test_payload_mismatch_raises`
- `test_nested_mismatch`
