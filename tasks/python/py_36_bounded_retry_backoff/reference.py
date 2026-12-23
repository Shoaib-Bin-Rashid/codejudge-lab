def backoff_ms(attempt: int, base_ms: int = 100, cap_ms: int = 5000) -> int:
    if attempt < 0 or base_ms <= 0 or cap_ms < base_ms: raise ValueError('invalid')
    return min(cap_ms, base_ms * (2 ** min(attempt, 30)))
