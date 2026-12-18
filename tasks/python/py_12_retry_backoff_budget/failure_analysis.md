# Failure Analysis — py_12_retry_backoff_budget

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. `2.0 ** 5000` throws `OverflowError` on long-running workers with high retry counters.
2. Clamps `delay` to `remaining_budget` instead of aborting (`None`), causing requests to waste the entire remaining SLA sleeping only to time out immediately on retry.
3. Multiplies `Retry-After` by `jitter_factor`, hammering rate-limited upstream APIs early.

## Failing Benchmark Tests
- `test_retry_after_not_shortened_by_jitter`
- `test_delay_exceeding_budget_returns_none`
- `test_huge_attempt_no_overflow_error`
