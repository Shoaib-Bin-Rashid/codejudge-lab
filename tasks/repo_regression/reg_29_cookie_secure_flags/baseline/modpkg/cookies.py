def build_session_cookie(val: str) -> str:
    return f'sid={val}; Path=/'  # BUG: missing HttpOnly, Secure, SameSite!
