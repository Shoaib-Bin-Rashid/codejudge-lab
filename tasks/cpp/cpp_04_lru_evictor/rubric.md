# Grading Rubric — cpp_04_lru_evictor (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Update-in-place MRU promotion | 35 | Updating an existing key via `put()` promotes it to most-recently-used |
| Clean `erase()` capacity reclamation | 35 | Removing a key erases both map entry and list node so capacity never leaks |
| Non-refreshing `peek()` & eviction | 30 | `peek()` preserves recency; full cache evicts true LRU key |
