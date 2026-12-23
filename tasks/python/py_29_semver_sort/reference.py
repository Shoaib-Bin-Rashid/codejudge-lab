import re
_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?(?:\+[0-9A-Za-z.-]+)?$")
def _parse(v: str):
    m = _RE.match(v)
    if not m: raise ValueError("bad semver")
    pre = m.group(4).split(".") if m.group(4) else []
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))), pre
def compare_semver(a: str, b: str) -> int:
    ca, pa = _parse(a); cb, pb = _parse(b)
    if ca != cb: return -1 if ca < cb else 1
    if not pa and not pb: return 0
    if not pa: return 1
    if not pb: return -1
    for x, y in zip(pa, pb):
        nx, ny = x.isdigit(), y.isdigit()
        if nx and ny:
            if int(x) != int(y): return -1 if int(x) < int(y) else 1
        elif nx != ny:
            return -1 if nx else 1
        elif x != y:
            return -1 if x < y else 1
    return -1 if len(pa) < len(pb) else (1 if len(pa) > len(pb) else 0)
