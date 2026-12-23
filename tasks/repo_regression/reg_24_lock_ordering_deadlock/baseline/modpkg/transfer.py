def lock_pair(a: str, b: str) -> tuple[str, str]:
    return (a, b)  # BUG: non-canonical order risks deadlock!
