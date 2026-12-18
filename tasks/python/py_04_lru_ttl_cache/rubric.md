# Grading Rubric — py_04_lru_ttl_cache (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Purge-before-evict invariant | 30 | Expired entries are purged before evicting any live LRU key on `put()` |
| Non-refreshing `peek()` | 25 | `peek()` returns live value without promoting key to MRU |
| Exact TTL expiration boundary | 20 | `now >= expires_at` is treated as expired |
| Standard LRU behavior | 15 | `get()` and update-`put()` promote key to MRU |
| Input validation | 10 | Rejects `capacity <= 0` and `ttl <= 0` |
