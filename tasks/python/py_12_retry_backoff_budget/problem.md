# Task py_12: Retry Backoff Calculator with Retry-After & Deadline Budget

## Problem Statement
Implement `compute_retry_delay(attempt: int, base_delay: float, max_delay: float, remaining_budget: float, retry_after: float | None = None, jitter_factor: float = 1.0) -> float | None`:
- `attempt`: 0-indexed failed attempt count (`attempt >= 0`, else raise `ValueError`).
- `base_delay > 0`, `max_delay >= base_delay`, `0.0 <= jitter_factor <= 1.0`, else raise `ValueError`.
- Exponential delay: `raw = min(max_delay, base_delay * (2 ** attempt)) * jitter_factor`. When `retry_after is None`, `delay = raw`.
- **Retry-After Precedence:** If `retry_after is not None`:
  - `retry_after < 0` raises `ValueError`.
  - Otherwise respect the server's `retry_after` directly: `delay = retry_after`, NOT multiplied by jitter, NOT shortened below `retry_after` and NOT capped by `max_delay` (e.g. `retry_after=15.0` with `max_delay=10.0` gives `15.0`), UNLESS `retry_after > remaining_budget`, in which case return `None` (cannot wait longer than the caller's deadline budget!).
- **Deadline Budget Enforcement:**
  - If `remaining_budget <= 0` or `delay > remaining_budget`: return `None` (do NOT sleep past the request deadline!).
  - `delay == remaining_budget` is allowed.
  - Otherwise return `float(delay)`.
  - Argument validation comes first: invalid arguments raise `ValueError` even when the budget is exhausted.
- **Overflow Protection:** Very large `attempt` (e.g., `attempt = 5000`) MUST NOT raise `OverflowError` on `2 ** attempt` float conversion; cap cleanly at `max_delay`.

All parameters may be passed by keyword (e.g. `remaining_budget=5.0`, `retry_after=10.0`, `jitter_factor=0.5`).

## Examples
```python
compute_retry_delay(2, 1.0, 10.0, 100.0, jitter_factor=0.5)                   # 2.0   (min(10, 1 * 2**2) * 0.5)
compute_retry_delay(5, 1.0, 10.0, 100.0)                                      # 10.0  (capped at max_delay)
compute_retry_delay(0, 1.0, 10.0, 60.0, retry_after=15.0, jitter_factor=0.25) # 15.0
compute_retry_delay(3, 1.0, 30.0, remaining_budget=5.0)                       # None  (8.0 > 5.0)
compute_retry_delay(2, 1.0, 10.0, remaining_budget=4.0)                       # 4.0
```
