import re
def parse_env(text: str) -> dict[str, str]:
    env = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith('#'): continue
        if '=' not in s: raise ValueError('syntax')
        k, v = s.split('=', 1)
        k = k.strip()
        if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', k): raise ValueError('key')
        v = v.strip()
        if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")): v = v[1:-1]
        env[k] = v
    return env
