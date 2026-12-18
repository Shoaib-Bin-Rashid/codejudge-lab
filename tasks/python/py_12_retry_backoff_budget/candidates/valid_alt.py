from __future__ import annotations

import math


def compute_retry_delay(
    attempt: int,
    base_delay: float,
    max_delay: float,
    remaining_budget: float,
    retry_after: float | None = None,
    jitter_factor: float = 1.0,
) -> float | None:
    if attempt < 0 or base_delay <= 0 or max_delay < base_delay or not (0.0 <= jitter_factor <= 1.0):
        raise ValueError("Invalid retry parameters")
    if retry_after is not None and retry_after < 0:
        raise ValueError("Negative retry_after")
    if remaining_budget <= 0:
        return None

    if retry_after is not None:
        return float(retry_after) if retry_after <= remaining_budget else None

    max_exp = math.ceil(math.log2(max_delay / base_delay)) if max_delay > base_delay else 0
    if attempt >= max_exp:
        base = float(max_delay)
    else:
        base = min(float(max_delay), base_delay * float(1 << attempt))
    delay = base * jitter_factor
    return None if delay > remaining_budget else delay
