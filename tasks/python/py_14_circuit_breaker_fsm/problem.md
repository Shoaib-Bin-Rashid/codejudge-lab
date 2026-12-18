# Task py_14: Circuit Breaker FSM with Single-Probe Half-Open Gate

## Problem Statement
Implement `CircuitBreaker(failure_threshold: int, recovery_timeout: float)`:
- Validate `failure_threshold >= 1` and `recovery_timeout > 0`, else raise `ValueError`.
- States: `"CLOSED"`, `"OPEN"`, `"HALF_OPEN"`.
- `state(now: float) -> str`:
  - Returns `"HALF_OPEN"` if currently `"OPEN"` and `now >= opened_at + recovery_timeout`; otherwise current state.
- `allow_request(now: float) -> bool`:
  - In `"CLOSED"`: returns `True`.
  - In `"OPEN"`: if `now < opened_at + recovery_timeout`, returns `False`. Otherwise transitions to `"HALF_OPEN"`, reserves the **single probe slot**, and returns `True`.
  - In `"HALF_OPEN"`: **ONLY ONE** in-flight probe request is allowed at a time! While a probe is in flight, subsequent `allow_request()` calls MUST return `False` (preventing thundering-herd recovery storms!).
- `record_success(now: float) -> None`:
  - Resets consecutive failure counter to `0`, releases any probe lock, and transitions to `"CLOSED"`.
- `record_failure(now: float) -> None`:
  - In `"HALF_OPEN"`: immediately transitions back to `"OPEN"` with `opened_at = now` and releases probe lock!
  - In `"CLOSED"`: increments consecutive failures; if `>= failure_threshold`, transitions to `"OPEN"` with `opened_at = now`.
