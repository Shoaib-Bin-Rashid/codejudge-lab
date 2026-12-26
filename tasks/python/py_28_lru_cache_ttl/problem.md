# LRU Cache with Monotonic TTL Expiration

## Task
Implement a cache with a size limit, least-recently-used eviction and a time-to-live, driven by an explicit clock (`now`). Arguments are passed positionally.

Use only the Python standard library and define exactly this interface:

```python
class TTLCache:
    def __init__(self, max_size: int, ttl: float) -> None: ...
    def put(self, key: str, value: object, now: float) -> None: ...
    def get(self, key: str, now: float) -> object | None: ...
```

## Requirements
- `max_size` and `ttl` must both be > 0; otherwise raise `ValueError`.
- `put(key, value, now)` stores the value with expiry time `now + ttl` and makes the key the most recently used. If the key already exists its value and expiry are replaced. If the key is new and the cache already holds `max_size` entries, the least recently used entry is evicted first.
- `get(key, now)` returns `None` for a missing key. An entry is expired when `now >= expiry` (so it is already expired at exactly `put time + ttl`); an expired entry is removed and `None` is returned.
- A successful `get` makes the key the most recently used, so it is not the next one evicted.

## Examples
```python
c = TTLCache(2, 10)
c.put('a', 1, 0)
c.put('b', 2, 1)
c.get('a', 2)  # -> 1
c.put('c', 3, 3)
c.get('b', 4)  # -> None
c.get('a', 4)  # -> 1
c.get('a', 10)  # -> None
```
