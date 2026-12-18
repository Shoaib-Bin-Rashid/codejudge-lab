# Failure Analysis — py_04_lru_ttl_cache

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. `put()` evicts the LRU slot before clearing expired entries, causing a live entry (`live_old`) to be evicted while a dead expired entry (`short_new`) occupies capacity.
2. `peek()` delegates to `get()`, silently mutating LRU recency order and breaking non-invasive observability/metrics callers.

## Failing Benchmark Tests
- `test_peek_does_not_refresh_recency`
- `test_expired_entry_purged_before_evicting_live_lru`
