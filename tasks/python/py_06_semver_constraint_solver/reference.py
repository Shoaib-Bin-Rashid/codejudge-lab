from __future__ import annotations

import re

_SEMVER_RE = re.compile(
    r"^(?P<maj>0|[1-9]\d*)\.(?P<min>0|[1-9]\d*)\.(?P<pat>0|[1-9]\d*)"
    r"(?:-(?P<pre>[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+(?P<build>[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)


def parse_semver(version: str) -> tuple[int, int, int, tuple[int | str, ...]]:
    m = _SEMVER_RE.match(version.strip())
    if not m:
        raise ValueError(f"Invalid semver: {version!r}")
    pre_raw = m.group("pre")
    pre_parts: list[int | str] = []
    if pre_raw is not None:
        for tok in pre_raw.split("."):
            if tok.isdigit():
                if len(tok) > 1 and tok.startswith("0"):
                    raise ValueError(f"Leading zero in numeric prerelease: {tok!r}")
                pre_parts.append(int(tok))
            else:
                pre_parts.append(tok)
    return (int(m.group("maj")), int(m.group("min")), int(m.group("pat")), tuple(pre_parts))


def _cmp_parsed(a: tuple[int, int, int, tuple[int | str, ...]], b: tuple[int, int, int, tuple[int | str, ...]]) -> int:
    if a[:3] != b[:3]:
        return -1 if a[:3] < b[:3] else 1
    pa, pb = a[3], b[3]
    if not pa and not pb:
        return 0
    if not pa:
        return 1
    if not pb:
        return -1
    for x, y in zip(pa, pb):
        if x == y:
            continue
        if isinstance(x, int) and isinstance(y, int):
            return -1 if x < y else 1
        if isinstance(x, int):
            return -1
        if isinstance(y, int):
            return 1
        return -1 if x < y else 1
    if len(pa) == len(pb):
        return 0
    return -1 if len(pa) < len(pb) else 1


def compare_semver(a: str, b: str) -> int:
    return _cmp_parsed(parse_semver(a), parse_semver(b))


def _expand_clause(clause: str) -> list[tuple[str, tuple[int, int, int, tuple[int | str, ...]]]]:
    if clause.startswith("^"):
        v = parse_semver(clause[1:])
        maj, mn, pat, _ = v
        if maj > 0:
            upper = (maj + 1, 0, 0, ())
        elif mn > 0:
            upper = (0, mn + 1, 0, ())
        else:
            upper = (0, 0, pat + 1, ())
        return [(">=", v), ("<", upper)]
    if clause.startswith("~"):
        v = parse_semver(clause[1:])
        maj, mn, _, _ = v
        return [(">=", v), ("<", (maj, mn + 1, 0, ()))]
    for op in (">=", "<=", ">", "<", "="):
        if clause.startswith(op):
            return [(op, parse_semver(clause[len(op):]))]
    return [("=", parse_semver(clause))]


def satisfies(version: str, constraint: str) -> bool:
    v = parse_semver(version)
    clauses = [c for c in constraint.strip().split() if c]
    if not clauses:
        raise ValueError("Empty constraint")

    comparators: list[tuple[str, tuple[int, int, int, tuple[int | str, ...]]]] = []
    for cl in clauses:
        comparators.extend(_expand_clause(cl))

    if v[3]:
        allowed_pre = any(bool(target[3]) and target[:3] == v[:3] for _, target in comparators)
        if not allowed_pre:
            return False

    for op, target in comparators:
        c = _cmp_parsed(v, target)
        if op == "=" and c != 0:
            return False
        if op == ">=" and c < 0:
            return False
        if op == "<=" and c > 0:
            return False
        if op == ">" and c <= 0:
            return False
        if op == "<" and c >= 0:
            return False
    return True
