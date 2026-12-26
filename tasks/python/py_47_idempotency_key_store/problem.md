# Idempotency Key Conflict Detector

## Task
Implement an in-memory idempotency-key store. `run(key, payload, fn)` executes `fn(payload)` at most once per key. `payload` is a JSON-serialisable dict and `fn` is a one-argument callable.

Use only the Python standard library and define exactly this interface:

```python
class IdempotencyStore:
    def __init__(self) -> None: ...
    def run(self, key: str, payload: dict, fn) -> tuple[object, bool]: ...
```

## Requirements
- First call for a `key`: call `fn(payload)` once, remember its result together with the payload, and return `(result, False)`.
- Later call with the same `key` and an equal payload: do not call `fn`; return `(stored_result, True)`.
- Payload equality is by content: dict key order does not matter (`{'a': 1, 'b': 2}` equals `{'b': 2, 'a': 1}`) and nested values are compared too (`{'x': [1]}` differs from `{'x': [2]}`).
- Later call with the same `key` and a different payload: raise `ValueError` and do not call `fn`.
- Different keys are independent of each other.

## Examples
```python
s = IdempotencyStore()
s.run('k1', {'a': 1, 'b': 2}, lambda p: p['a'] + p['b'])  # -> (3, False)
s.run('k1', {'b': 2, 'a': 1}, lambda p: 999)  # -> (3, True)
s.run('k1', {'a': 999}, lambda p: 0)  # raises ValueError
s.run('k2', {'a': 999}, lambda p: 0)  # -> (0, False)
```
