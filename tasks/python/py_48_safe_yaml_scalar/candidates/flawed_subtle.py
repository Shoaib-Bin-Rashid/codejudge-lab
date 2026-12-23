def parse_scalar(raw: str):
    s = raw.strip()
    if s == 'true': return True
    if s == 'false': return False
    try: return int(s)
    except ValueError: return s  # BUG: misses null/~ and case-insensitive True/False!
