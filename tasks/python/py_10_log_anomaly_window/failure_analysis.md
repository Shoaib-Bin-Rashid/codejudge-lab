# Failure Analysis — py_10_log_anomaly_window

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Assumes events arrive in monotonic timestamp order, failing completely on real distributed log streams.
2. Uses `t - window_sec` instead of `t - window_sec + 1`, creating an off-by-one window of width `window_sec + 1` (false-positive alerts).
3. Emits duplicate timestamps `[42, 42]` when multiple errors share timestamp `42`.

## Failing Benchmark Tests
- `test_out_of_order_events_handled`
- `test_inclusive_window_boundary_exact`
- `test_same_timestamp_burst_deduplicated`
