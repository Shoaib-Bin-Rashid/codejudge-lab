import re
def norm_hex_color(c: str) -> str:
    s = c.strip()
    if re.fullmatch(r'#[0-9A-Fa-f]{3}', s):
        return '#' + ''.join(ch * 2 for ch in s[1:]).lower()
    if re.fullmatch(r'#[0-9A-Fa-f]{6}', s):
        return s.lower()
    raise ValueError('bad color')
