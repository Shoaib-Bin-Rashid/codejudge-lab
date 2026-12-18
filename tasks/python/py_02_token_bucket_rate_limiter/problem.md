# Task py_02: Deterministic Token Bucket Rate Limiter

## Problem Statement
Implement class `TokenBucket(capacity: float, refill_rate: float, initial_tokens: float | None = None, start_time: float = 0.0)`:
- `capacity`: maximum token capacity (`> 0`). Raise `ValueError` if `capacity <= 0`.
- `refill_rate`: tokens added per second (`>= 0`). Raise `ValueError` if `refill_rate < 0`.
- `initial_tokens`: starting tokens (defaults to `capacity`). Must satisfy `0 <= initial_tokens <= capacity`, else raise `ValueError`.
- `allow(cost: float, now: float) -> bool`: refills elapsed tokens up to `capacity`, then consumes `cost` if available and returns `True`; otherwise returns `False` without deducting tokens.
- `tokens_available(now: float) -> float`: returns current available tokens at timestamp `now` without consuming tokens.
- `retry_after(cost: float, now: float) -> float`: returns seconds needed before `cost` tokens will be available (`0.0` if immediately available; `float('inf')` if `cost > capacity` or `refill_rate == 0` when insufficient).

## Requirements & Edge Cases
1. `cost < 0` MUST raise `ValueError`. `cost == 0` always succeeds (`True`) without consuming tokens (still updating refill state if `now > last_time`).
2. **Backward Clock Skew Protection:** If `now < last_time`, elapsed time MUST be clamped to `0.0` (never subtract tokens on clock jitter) and `last_time` MUST NOT move backward.
3. **Capacity Ceiling:** Refill MUST never exceed `capacity`.
4. **Atomic Rejection:** When `cost > available`, zero tokens are deducted.
5. **Impossible Requests:** If `cost > capacity`, `allow()` returns `False` and `retry_after()` returns `math.inf`.
