def mask_email(addr: str) -> str:
    u, d = addr.split('@')
    return u[0] + '***@' + d
