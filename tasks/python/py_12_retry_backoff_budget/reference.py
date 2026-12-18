from __future__ import annotations


def compute_retry_delay(
    attempt: int,
    base_delay: float,
    max_delay: float,
    remaining_budget: float,
    retry_after: float | None = None,
    jitter_factor: float = 1.0,
) -> float | None:
    if attempt < 0:
        raise ValueError("attempt must be >= 0")
    if base_delay <= 0 or max_delay < base_delay:
        raise ValueError("invalid base_delay/max_delay")
    if not (0.0 <= jitter_factor <= 1.0):
        raise ValueError("jitter_factor must be in [0, 1]")
    if retry_after is not None and retry_after < 0:
        raise ValueError("retry_after must be >= 0")
    if remaining_budget <= 0:
        return None

    if retry_after is not None:
        delay = float(retry_after)
    else:
        # Avoid float OverflowError for huge attempt counts by capping exponent
        if attempt >= 1024:
            capped = float(max_delay)
        else:
            raw = base_delay * (2.0 ** attempt)
            capped = min(float(max_delay), raw)
        delay = capped * jitter_factor

    if delay > remaining_budget:
        return None
    return float(delay)
