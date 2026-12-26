# Failure Analysis — py_28_lru_cache_ttl

## Defect in `candidates/flawed_subtle.py`
`get` does not mark the key as recently used, so eviction is by insertion order rather than by use, and the expiry test is `now > exp` instead of `now >= exp`, so an entry is still served at the exact instant its TTL ends.

## Exposing Input
```python
c = TTLCache(2, 10)
c.put('a', 1, 0)
c.get('a', 10)
```
- Last line: reference `None`, flawed solution `1`.
```python
c = TTLCache(2, 10)
c.put('a', 1, 0)
c.put('b', 2, 1)
c.get('a', 2)
c.put('c', 3, 3)
(c.get('a', 4), c.get('b', 4))
```
- Last line: reference `(1, None)`, flawed solution `(None, 2)`.

## Failing Benchmark Tests
- `test_exact_ttl_boundary_expired`
- `test_lru_touch_updates_recency`
