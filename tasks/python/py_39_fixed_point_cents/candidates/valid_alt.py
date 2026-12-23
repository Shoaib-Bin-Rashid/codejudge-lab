import re
def dollars_to_cents(raw: str) -> int:
    if not isinstance(raw, str): raise ValueError('type')
    m = re.fullmatch(r'([+-]?)(\d+)(?:\.(\d{1,2}))?', raw.strip())
    if not m: raise ValueError('format')
    sign = -1 if m.group(1) == '-' else 1
    whole = int(m.group(2))
    frac = int((m.group(3) or '').ljust(2, '0'))
    return sign * (whole * 100 + frac)
