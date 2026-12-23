HEX = set('0123456789abcdef')
def norm_hex_color(c: str) -> str:
    s = c.strip().lower()
    if not s.startswith('#') or any(ch not in HEX for ch in s[1:]): raise ValueError('bad')
    if len(s) == 4: return '#' + s[1]*2 + s[2]*2 + s[3]*2
    if len(s) == 7: return s
    raise ValueError('bad len')
