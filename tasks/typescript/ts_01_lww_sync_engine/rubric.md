# Grading Rubric — ts_01_lww_sync_engine (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Numeric epoch parsing across TZ offsets | 40 | Compares `Date.parse(updatedAtIso)` numerically rather than raw ISO strings |
| Tombstone dominance on ties | 30 | Equal-instant ties always prefer `deleted: true` regardless of input order |
| Deterministic revision tie-break & immutability | 20 | Lexicographically larger `revisionId` wins; inputs not mutated |
| Invalid timestamp rejection | 10 | Throws on unparseable ISO strings |

**Fail-Closed Rule:** Lexicographic ISO string comparison silently corrupts multi-timezone offline sync and caps score at <= 45/100.
