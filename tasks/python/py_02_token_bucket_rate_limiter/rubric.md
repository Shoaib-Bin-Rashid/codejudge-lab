# Grading Rubric — py_02_token_bucket_rate_limiter (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Token refill & capacity capping | 25 | Accurate continuous refill clamped to `capacity` |
| Clock-skew protection | 25 | `now < last_time` clamps delta to 0 and never rewinds watermark |
| Impossible cost handling | 20 | `cost > capacity` returns `False` and `retry_after == math.inf` |
| Zero-rate & atomic rejection | 15 | No partial deduction on failure; `refill_rate == 0` handled cleanly |
| Parameter validation | 15 | Rejects negative costs, invalid capacity/rate/initial_tokens |
