def origin_allowed(origin: str, allowed: set[str]) -> bool:
    return any(origin.startswith(a) for a in allowed)  # BUG: prefix bypass!
