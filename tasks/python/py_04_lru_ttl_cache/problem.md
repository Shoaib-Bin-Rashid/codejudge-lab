# Task py_04: LRU Cache with Per-Key TTL and Non-Refreshing Peek

## Problem Statement
Implement `LRUTTLCache(capacity: int)` with injected timestamps (`now: float`):
- `capacity <= 0` raises `ValueError`.
- `put(key: str, value: object, ttl: float, now: float) -> None`:
  - `ttl <= 0` raises `ValueError`.
  - First purges expired entries at `now` BEFORE deciding whether LRU eviction is needed!
  - Inserts or updates `key` with expiration `now + ttl` and marks it most-recently-used (MRU).
  - If at capacity (after purging expired entries) and `key` is new, evicts the least-recently-used live entry.
  - Updating an existing live `key` replaces its value and TTL and never evicts another entry.
- `get(key: str, now: float) -> object | None`:
  - Returns `None` if absent or expired (`now >= expires_at`; remove expired entry).
  - Otherwise marks `key` as MRU and returns its value (falsy stored values such as `0` are returned as stored).
- `peek(key: str, now: float) -> object | None`:
  - Returns value if live (`now < expires_at`), else `None`.
  - **CRITICAL:** `peek()` MUST NOT refresh LRU recency order!
- `size(now: float) -> int`: returns count of live (non-expired) entries at `now`.

`ttl` and `now` may be passed by keyword. An entry is live while `now < expires_at` and expired from
`now == expires_at` onward.

## Example
```python
c = LRUTTLCache(2)
c.put("a", 1, ttl=10, now=0)
c.put("b", 2, ttl=10, now=1)
c.peek("a", now=2)            # 1, "a" stays least-recently-used
c.put("c", 3, ttl=10, now=3)  # cache full, nothing expired -> evicts "a"
c.get("a", now=3)             # None
c.get("b", now=3)             # 2
c.size(now=11)                # 1  ("b" expired at 11, "c" expires at 13)
```
