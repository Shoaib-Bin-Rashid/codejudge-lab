# Task py_12: Retry Backoff Calculator with Retry-After & Deadline Budget

## Problem Statement
Implement `compute_retry_delay(attempt: int, base_delay: float, max_delay: float, remaining_budget: float, retry_after: float | None = None, jitter_factor: float = 1.0) -> float | None`:
- `attempt`: 0-indexed failed attempt count (`attempt >= 0`, else raise `ValueError`).
- `base_delay > 0`, `max_delay >= base_delay`, `0.0 <= jitter_factor <= 1.0`, else raise `ValueError`.
- Exponential delay: `raw = min(max_delay, base_delay * (2 ** attempt)) * jitter_factor`.
- **Retry-After Precedence:** If `retry_after is not None`:
  - `retry_after < 0` raises `ValueError`.
  - Effective delay is `max(raw, min(retry_after, max_delay))` when `retry_after <= max_delay`, Wait — exact contract:
    if `retry_after is not None`, respect the server's `retry_after` directly (`delay = retry_after`, NOT multiplied by jitter and NOT shortened below `retry_after`), UNLESS `retry_after > remaining_budget`, in which case return `None` (cannot wait longer than the caller's deadline budget!).
- **Deadline Budget Enforcement:**
  - If `remaining_budget <= 0` or `delay > remaining_budget`: return `None` (do NOT sleep past the request deadline!).
  - Otherwise return `float(delay)`.
- **Overflow Protection:** Very large `attempt` (e.g., `attempt = 5000`) MUST NOT raise `OverflowError` on `2 ** attempt` float conversion; cap cleanly at `max_delay`.
