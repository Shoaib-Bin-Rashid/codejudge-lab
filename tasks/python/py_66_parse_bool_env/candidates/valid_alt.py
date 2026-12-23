TRUTHY = {'1','true','yes','on'}; FALSY = {'0','false','no','off'}
def parse_bool(raw: str | None, default: bool = False) -> bool:
    if raw is None or raw.strip() == '': return default
    tok = raw.strip().lower()
    if tok in TRUTHY: return True
    if tok in FALSY: return False
    raise ValueError('bad bool')
