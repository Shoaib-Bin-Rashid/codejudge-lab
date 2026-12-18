# Task py_04: LRU Cache with Per-Key TTL and Non-Refreshing Peek

## Problem Statement
Implement `LRUTTLCache(capacity: int)` with injected timestamps (`now: float`):
- `capacity <= 0` raises `ValueError`.
- `put(key: str, value: object, ttl: float, now: float) -> None`:
  - `ttl <= 0` raises `ValueError`.
  - First purges expired entries at `now` BEFORE deciding whether LRU eviction is needed!
  - Inserts or updates `key` with expiration `now + ttl` and marks it most-recently-used (MRU).
  - If at capacity (after purging expired entries) and `key` is new, evicts the least-recently-used live entry.
- `get(key: str, now: float) -> object | None`:
  - Returns `None` if absent or expired (`now >= expires_at`; remove expired entry).
  - Otherwise marks `key` as MRU and returns its value.
- `peek(key: str, now: float) -> object | None`:
  - Returns value if live (`now < expires_at`), else `None`.
  - **CRITICAL:** `peek()` MUST NOT refresh LRU recency order!
- `size(now: float) -> int`: returns count of live (non-expired) entries at `now`.
