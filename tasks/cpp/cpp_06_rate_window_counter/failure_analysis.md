# Failure Analysis — cpp_06_rate_window_counter

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Computes `uint64_t cutoff = ts_ms - window_ + 1`. Whenever `ts_ms < window_` (e.g., freshly booted embedded/service monotonic clocks), unsigned arithmetic wraps to `~1.84e19` and pops every valid event out of the deque.

## Why Naive Tests Miss It
- All tests using large timestamps (`ts_ms = 5000`, `window = 50`) pass (`4/8` checks pass).

## Failing Benchmark Checks
- `no_uint64_underflow_near_zero`
- `exact_boundary_included`
- `event_at_0_expired_at_1000`
- `event_at_5_expired_at_1005`

## Engineering Fix
Avoid subtracting `window_` from `now_ms` without guarding `now_ms >= window_`, or compare `(now_ms - event) >= window_` after confirming `event <= now_ms`.
