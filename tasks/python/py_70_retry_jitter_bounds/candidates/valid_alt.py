def jitter_range(base_ms: int, pct: float) -> tuple[int, int]:
    if base_ms < 0 or pct < 0.0 or pct > 1.0: raise ValueError('bad')
    d = int(base_ms * pct)
    return (base_ms - d, base_ms + d)
