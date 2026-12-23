def parse_bool(raw: str | None, default: bool = False) -> bool:
    if raw is None or not raw.strip(): return default
    v = raw.strip().lower()
    if v in ('1', 'true', 'yes', 'on'): return True
    if v in ('0', 'false', 'no', 'off'): return False
    raise ValueError(f'invalid bool: {raw}')
