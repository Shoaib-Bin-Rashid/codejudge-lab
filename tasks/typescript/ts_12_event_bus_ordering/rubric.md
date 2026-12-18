# Grading Rubric — ts_12_event_bus_ordering (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Snapshot iteration (self-unsub & mid-emit add safe) | 45 | Never skips handlers on splice and never fires newly added handlers in same emit |
| Handler exception isolation | 35 | Catches errors and invokes all remaining subscribers, returning `Error[]` |
| Registration order & listener accounting | 20 | Preserves FIFO dispatch and idempotent unsubscribe |
