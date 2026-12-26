# Deterministic Token Bucket Rate Limiter

## Task
Implement a token-bucket rate limiter driven by an explicit clock (`now`, in seconds, starting at 0). Arguments are passed positionally.

Use only the Python standard library and define exactly this interface:

```python
class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None: ...
    def allow(self, now: float, cost: float = 1.0) -> bool: ...
```

## Requirements
- The bucket starts full with `capacity` tokens at time 0. `capacity` must be > 0 and `refill_per_sec` must be >= 0 (a rate of 0 is valid); otherwise raise `ValueError`.
- `allow(now, cost)` first refills: `tokens = min(capacity, tokens + (now - last_time) * refill_per_sec)`, then records `now` as the last time. Tokens never exceed `capacity`, however long the bucket was idle.
- If `tokens >= cost`, subtract `cost` and return `True`; otherwise return `False` and leave the tokens unchanged.
- A `cost` of 0 is always allowed and consumes nothing. A negative `cost` raises `ValueError`.
- If `now` is earlier than the `now` of the previous call, raise `ValueError`.

## Examples
```python
tb = TokenBucket(2, 1)
tb.allow(0)  # -> True
tb.allow(0)  # -> True
tb.allow(0)  # -> False
tb.allow(1.0)  # -> True

tb = TokenBucket(2, 10)
[tb.allow(100), tb.allow(100), tb.allow(100)]  # -> [True, True, False]
```
