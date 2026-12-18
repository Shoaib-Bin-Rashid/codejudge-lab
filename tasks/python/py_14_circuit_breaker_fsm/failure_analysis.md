# Failure Analysis — py_14_circuit_breaker_fsm

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Allows unlimited concurrent requests during `HALF_OPEN`, triggering a thundering herd against a recovering dependency.
2. Fails to reset `_failures = 0` in `record_success()`, so a single transient error later immediately trips the breaker even with `failure_threshold = 2`.

## Failing Benchmark Tests
- `test_half_open_allows_only_single_concurrent_probe`
- `test_half_open_success_closes_and_resets_counter`
- `test_success_in_closed_resets_consecutive_failures`
