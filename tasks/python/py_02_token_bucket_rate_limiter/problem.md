# Task py_02: Deterministic Token Bucket Rate Limiter

## Problem Statement
Implement class `TokenBucket(capacity: float, refill_rate: float, initial_tokens: float | None = None, start_time: float = 0.0)`:
- `capacity`: maximum token capacity (`> 0`). Raise `ValueError` if `capacity <= 0`.
- `refill_rate`: tokens added per second (`>= 0`). Raise `ValueError` if `refill_rate < 0`.
- `initial_tokens`: starting tokens (defaults to `capacity`). Must satisfy `0 <= initial_tokens <= capacity`, else raise `ValueError`.
- `start_time`: the initial `last_time`, i.e. the timestamp at which the bucket holds its starting tokens.
- `allow(cost: float, now: float) -> bool`: refills elapsed tokens up to `capacity`, then consumes `cost` if available and returns `True`; otherwise returns `False` without deducting tokens.
- `tokens_available(now: float) -> float`: returns current available tokens at timestamp `now` without consuming tokens.
- `retry_after(cost: float, now: float) -> float`: returns seconds needed before `cost` tokens will be available (`0.0` if immediately available; `float('inf')` if `cost > capacity` or `refill_rate == 0` when insufficient). Otherwise the wait is `(cost - available) / refill_rate`, where `available` is `tokens_available(now)`. Does not consume tokens.

All constructor parameters and `now` may be passed by keyword (e.g. `TokenBucket(capacity=5, refill_rate=1.0, start_time=10.0)`, `allow(3, now=10.0)`). `allow` returns a real `bool`.

## Requirements & Edge Cases
1. `cost < 0` MUST raise `ValueError`. `cost == 0` always succeeds (`True`) without consuming tokens (still updating refill state if `now > last_time`).
2. **Backward Clock Skew Protection:** If `now < last_time`, elapsed time MUST be clamped to `0.0` (never subtract tokens on clock jitter) and `last_time` MUST NOT move backward. For `now <= last_time`, `tokens_available(now)` is the current token count.
3. **Capacity Ceiling:** Refill MUST never exceed `capacity`.
4. **Atomic Rejection:** When `cost > available`, zero tokens are deducted.
5. **Impossible Requests:** If `cost > capacity`, `allow()` returns `False` and `retry_after()` returns `math.inf`.

## Example
```python
tb = TokenBucket(capacity=10, refill_rate=2.0, initial_tokens=1, start_time=0.0)
tb.retry_after(5, now=0.0)   # 2.0  (needs 4 more tokens at 2 tokens/s)
tb.allow(5, now=1.0)         # False (3 tokens available, nothing deducted)
tb.allow(5, now=2.0)         # True  (5 tokens available, 0 left)
tb.tokens_available(1.0)     # 0.0  (clock moved backward: no refill, no drain)
tb.tokens_available(3.0)     # 2.0
```
