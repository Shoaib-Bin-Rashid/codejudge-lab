# Task py_14: Circuit Breaker FSM with Single-Probe Half-Open Gate

## Problem Statement
Implement `CircuitBreaker(failure_threshold: int, recovery_timeout: float)`:
- Validate `failure_threshold >= 1` and `recovery_timeout > 0`, else raise `ValueError`.
- States: `"CLOSED"`, `"OPEN"`, `"HALF_OPEN"`. A new breaker starts in `"CLOSED"` with zero consecutive failures.
- `state(now: float) -> str`:
  - Returns `"HALF_OPEN"` if currently `"OPEN"` and `now >= opened_at + recovery_timeout`; otherwise current state.
  - Returns the plain state string. It is a query only: it never reserves the probe slot.
- `allow_request(now: float) -> bool`:
  - In `"CLOSED"`: returns `True`.
  - In `"OPEN"`: if `now < opened_at + recovery_timeout`, returns `False`. Otherwise transitions to `"HALF_OPEN"`, reserves the **single probe slot**, and returns `True`.
  - In `"HALF_OPEN"`: **ONLY ONE** in-flight probe request is allowed at a time! While a probe is in flight, subsequent `allow_request()` calls MUST return `False` (preventing thundering-herd recovery storms!).
- `record_success(now: float) -> None`:
  - Resets consecutive failure counter to `0`, releases any probe lock, and transitions to `"CLOSED"`.
- `record_failure(now: float) -> None`:
  - In `"HALF_OPEN"`: immediately transitions back to `"OPEN"` with `opened_at = now` and releases probe lock!
  - In `"CLOSED"`: increments consecutive failures; if `>= failure_threshold`, transitions to `"OPEN"` with `opened_at = now`.
  - The state used here is `state(now)`, so a failure recorded once the recovery timeout has elapsed counts as a `"HALF_OPEN"` failure.

`allow_request` returns a real `bool`. Constructor arguments may be passed positionally or by keyword.

## Example
```python
cb = CircuitBreaker(failure_threshold=2, recovery_timeout=10.0)
cb.state(0.0)             # "CLOSED"
cb.record_failure(0.0)
cb.record_failure(1.0)    # opens, opened_at = 1.0
cb.state(10.999)          # "OPEN"
cb.allow_request(10.999)  # False
cb.state(11.0)            # "HALF_OPEN"
cb.allow_request(11.0)    # True  (the single probe)
cb.allow_request(11.5)    # False (probe still in flight)
cb.record_failure(12.0)   # probe failed: "OPEN" again, opened_at = 12.0
cb.allow_request(21.9)    # False
cb.allow_request(22.0)    # True  (new probe)
cb.record_success(22.5)
cb.state(23.0)            # "CLOSED"
```
