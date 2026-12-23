def jitter_range(base_ms: int, pct: float) -> tuple[int, int]:
    if base_ms < 0 or not (0.0 <= pct <= 1.0): raise ValueError('invalid')
    delta = int(base_ms * pct)
    return (max(0, base_ms - delta), base_ms + delta)
