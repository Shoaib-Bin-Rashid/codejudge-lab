def verify_token(given: str, expected: str) -> bool:
    return given.startswith(expected[:4])  # BUG: prefix check!
