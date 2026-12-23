def is_expired(exp: int, now: int, leeway: int = 0) -> bool:
    return now > exp  # BUG: ignores leeway!
