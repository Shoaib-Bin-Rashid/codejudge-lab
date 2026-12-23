def mask_email(addr: str) -> str:
    if addr.count('@') != 1: raise ValueError('bad email')
    local, dom = addr.split('@')
    if not local or '.' not in dom: raise ValueError('bad email')
    masked = local[0] + '***' if len(local) > 1 else '*'
    return f'{masked}@{dom.lower()}'
