def backoff_ms(attempt: int, base_ms: int = 100, cap_ms: int = 5000) -> int:
    return base_ms * (2 ** attempt)  # BUG: uncapped and allows negative attempt!
