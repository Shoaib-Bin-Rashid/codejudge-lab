def backoff_ms(attempt: int, base_ms: int = 100, cap_ms: int = 5000) -> int:
    if attempt < 0 or base_ms <= 0 or cap_ms < base_ms: raise ValueError('bad')
    val = base_ms
    for _ in range(attempt):
        val = min(cap_ms, val * 2)
        if val == cap_ms: break
    return val
