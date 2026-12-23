def _split(v: str):
    core_pre = v.split("+", 1)[0]
    core, _, pre = core_pre.partition("-")
    parts = core.split(".")
    if len(parts) != 3 or any(not p.isdigit() or (len(p) > 1 and p[0] == "0") for p in parts):
        raise ValueError("bad semver")
    return tuple(int(p) for p in parts), (pre.split(".") if pre else [])
def compare_semver(a: str, b: str) -> int:
    ca, pa = _split(a); cb, pb = _split(b)
    if ca != cb: return -1 if ca < cb else 1
    if bool(pa) != bool(pb): return -1 if pa else 1
    for x, y in zip(pa, pb):
        if x == y: continue
        if x.isdigit() and y.isdigit(): return -1 if int(x) < int(y) else 1
        if x.isdigit() != y.isdigit(): return -1 if x.isdigit() else 1
        return -1 if x < y else 1
    return -1 if len(pa) < len(pb) else (1 if len(pa) > len(pb) else 0)
