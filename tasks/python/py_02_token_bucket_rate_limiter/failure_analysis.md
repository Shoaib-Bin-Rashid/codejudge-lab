# Failure Analysis — py_02_token_bucket_rate_limiter

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Computes `elapsed = now - self._last_time` without clamping negative values, so NTP backward clock steps drain tokens and rewind `_last_time` (granting free future refill).
2. `retry_after(cost, now)` returns a finite positive delay even when `cost > capacity`, tricking callers into infinite retry loops for requests that can never succeed.

## Failing Benchmark Tests
- `test_backward_clock_skew_does_not_drain_tokens`
- `test_retry_after_impossible_cost_returns_inf`
