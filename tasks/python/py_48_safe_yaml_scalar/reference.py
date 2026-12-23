def parse_scalar(raw: str):
    s = raw.strip()
    lo = s.lower()
    if lo in ('null', 'none', '~', ''): return None
    if lo == 'true': return True
    if lo == 'false': return False
    try: return int(s)
    except ValueError: return s
