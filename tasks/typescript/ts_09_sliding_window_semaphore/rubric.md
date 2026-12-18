# Grading Rubric — ts_09_sliding_window_semaphore (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Idempotent single-use `release()` | 40 | Repeated calls never inflate permits or wake extra waiters |
| Strict FIFO waiter wakeup | 30 | Queued callers wake in arrival order (preventing starvation) |
| Concurrency ceiling & validation | 30 | Never exceeds `maxPermits`; rejects non-positive/float counts |
