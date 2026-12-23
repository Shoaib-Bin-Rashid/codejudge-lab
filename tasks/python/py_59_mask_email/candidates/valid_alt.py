def mask_email(addr: str) -> str:
    parts = addr.split('@')
    if len(parts) != 2 or not parts[0] or '.' not in parts[1]: raise ValueError('invalid')
    u, d = parts
    prefix = '*' if len(u) == 1 else u[0] + '***'
    return prefix + '@' + d.lower()
