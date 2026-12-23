def jitter_range(base_ms: int, pct: float) -> tuple[int, int]:
    d = int(base_ms * pct)
    return (base_ms - d, base_ms + d)  # BUG: allows pct>1 & negative base!
