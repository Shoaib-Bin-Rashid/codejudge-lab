def mask_email(addr: str) -> str:
    u, d = addr.split('@')
    return u[0] + '***@' + d  # BUG: misses single-char leak & domain case & validation!
