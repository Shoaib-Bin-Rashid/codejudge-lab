# Grading Rubric — py_14_circuit_breaker_fsm (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Single-probe half-open gate | 35 | Blocks concurrent requests while one half-open probe is in flight |
| Consecutive failure reset on success | 25 | `record_success()` resets failure counter so 1 future failure does not trip immediately |
| Half-open failure re-open | 20 | Immediate transition back to OPEN with fresh `recovery_timeout` |
| Boundaries & validation | 20 | Exact `opened_at + recovery_timeout` boundary; validates config |
