# Grading Rubric — py_12_retry_backoff_budget (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Deadline budget fail-fast | 30 | Returns `None` instead of sleeping when `delay > remaining_budget` |
| Server `Retry-After` respect | 25 | Never shrinks `retry_after` via jitter; aborts if `retry_after > remaining_budget` |
| Large-attempt overflow safety | 25 | Handles `attempt=5000` cleanly without `OverflowError` |
| Backoff math & validation | 20 | Accurate exponential cap, jitter scaling, and invalid parameter errors |
