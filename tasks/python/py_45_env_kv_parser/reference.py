def parse_env(text: str) -> dict[str, str]:
    out = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith('#'): continue
        if '=' not in line: raise ValueError('missing =')
        k, v = line.split('=', 1)
        k = k.strip()
        if not k or not k.replace('_', '').isalnum(): raise ValueError('bad key')
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"): v = v[1:-1]
        out[k] = v
    return out
