def parse_scalar(raw: str):
    s = raw.strip()
    if s == '' or s.lower() in {'null', 'none', '~'}: return None
    if s.lower() in {'true', 'false'}: return s.lower() == 'true'
    if (s.startswith(('+', '-')) and s[1:].isdigit()) or s.isdigit(): return int(s)
    return s
