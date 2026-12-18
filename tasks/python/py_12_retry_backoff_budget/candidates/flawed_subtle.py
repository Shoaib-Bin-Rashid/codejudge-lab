from __future__ import annotations


def compute_retry_delay(
    attempt: int,
    base_delay: float,
    max_delay: float,
    remaining_budget: float,
    retry_after: float | None = None,
    jitter_factor: float = 1.0,
) -> float | None:
    # Subtle bugs:
    # 1. `base_delay * (2.0 ** attempt)` raises OverflowError when attempt >= 1024!
    # 2. Clamps delay to remaining_budget instead of returning None when delay > remaining_budget (causes useless sleep right up to timeout)!
    # 3. Applies jitter_factor to server Retry-After, violating server rate-limit header!
    if attempt < 0 or base_delay <= 0 or max_delay < base_delay or not (0.0 <= jitter_factor <= 1.0):
        raise ValueError("invalid")
    if retry_after is not None and retry_after < 0:
        raise ValueError("invalid retry_after")
    if remaining_budget <= 0:
        return None
    if retry_after is not None:
        delay = retry_after * jitter_factor
    else:
        delay = min(max_delay, base_delay * (2.0 ** attempt)) * jitter_factor
    return min(delay, remaining_budget)
