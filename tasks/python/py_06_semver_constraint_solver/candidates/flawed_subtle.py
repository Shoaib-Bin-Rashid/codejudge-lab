from __future__ import annotations

import re

_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+([0-9A-Za-z.-]+))?$")


def parse_semver(version: str) -> tuple[int, int, int, tuple[int | str, ...]]:
    m = _RE.match(version.strip())
    if not m:
        raise ValueError("bad semver")
    pre = tuple(m.group(4).split(".")) if m.group(4) else ()
    return int(m.group(1)), int(m.group(2)), int(m.group(3)), pre


def compare_semver(a: str, b: str) -> int:
    pa, pb = parse_semver(a), parse_semver(b)
    if pa[:3] != pb[:3]:
        return -1 if pa[:3] < pb[:3] else 1
    if not pa[3] and not pb[3]:
        return 0
    if not pa[3]:
        return 1
    if not pb[3]:
        return -1
    return -1 if pa[3] < pb[3] else (1 if pa[3] > pb[3] else 0)


def satisfies(version: str, constraint: str) -> bool:
    v = parse_semver(version)
    for tok in constraint.split():
        if tok.startswith("^"):
            base = parse_semver(tok[1:])
            upper = f"{base[0] + 1}.0.0"
            if compare_semver(version, tok[1:]) < 0 or compare_semver(version, upper) >= 0:
                return False
        elif tok.startswith("~"):
            base = parse_semver(tok[1:])
            upper = f"{base[0]}.{base[1] + 1}.0"
            if compare_semver(version, tok[1:]) < 0 or compare_semver(version, upper) >= 0:
                return False
        elif tok.startswith(">="):
            if compare_semver(version, tok[2:]) < 0:
                return False
        elif tok.startswith("<="):
            if compare_semver(version, tok[2:]) > 0:
                return False
        elif tok.startswith(">"):
            if compare_semver(version, tok[1:]) <= 0:
                return False
        elif tok.startswith("<"):
            if compare_semver(version, tok[1:]) >= 0:
                return False
        else:
            t = tok[1:] if tok.startswith("=") else tok
            if compare_semver(version, t) != 0:
                return False
    return True
