def validate_port(raw: object) -> int:
    if isinstance(raw, bool) or not isinstance(raw, (int, str)): raise ValueError('bad type')
    s = str(raw).strip()
    if not s.isdigit(): raise ValueError('non-digit')
    p = int(s)
    if p < 1 or p > 65535: raise ValueError('range')
    return p
