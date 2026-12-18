from __future__ import annotations

import re

_PATTERN = re.compile(
    r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)


def parse_semver(version: str) -> tuple[int, int, int, tuple[int | str, ...]]:
    match = _PATTERN.fullmatch(version.strip())
    if match is None:
        raise ValueError("Malformed semver")
    maj, mn, pat, pre, _ = match.groups()
    pre_tuple: list[int | str] = []
    if pre is not None:
        for part in pre.split("."):
            if part.isascii() and part.isdigit():
                if part != "0" and part.startswith("0"):
                    raise ValueError("Leading zero in prerelease")
                pre_tuple.append(int(part))
            else:
                pre_tuple.append(part)
    return int(maj), int(mn), int(pat), tuple(pre_tuple)


def _sort_key(parsed: tuple[int, int, int, tuple[int | str, ...]]) -> tuple:
    maj, mn, pat, pre = parsed
    is_release = 1 if len(pre) == 0 else 0
    encoded_pre = tuple((0, item) if isinstance(item, int) else (1, item) for item in pre)
    return (maj, mn, pat, is_release, encoded_pre)


def compare_semver(a: str, b: str) -> int:
    ka, kb = _sort_key(parse_semver(a)), _sort_key(parse_semver(b))
    return -1 if ka < kb else (1 if ka > kb else 0)


def satisfies(version: str, constraint: str) -> bool:
    v = parse_semver(version)
    tokens = constraint.split()
    if not tokens:
        raise ValueError("Empty constraint")

    checks: list[tuple[str, tuple[int, int, int, tuple[int | str, ...]]]] = []
    for tok in tokens:
        if tok.startswith("^"):
            base = parse_semver(tok[1:])
            if base[0] != 0:
                hi = (base[0] + 1, 0, 0, ())
            elif base[1] != 0:
                hi = (0, base[1] + 1, 0, ())
            else:
                hi = (0, 0, base[2] + 1, ())
            checks.extend([(">=", base), ("<", hi)])
        elif tok.startswith("~"):
            base = parse_semver(tok[1:])
            checks.extend([(">=", base), ("<", (base[0], base[1] + 1, 0, ()))])
        elif tok.startswith((">=", "<=")):
            checks.append((tok[:2], parse_semver(tok[2:])))
        elif tok.startswith((">", "<", "=")):
            checks.append((tok[:1], parse_semver(tok[1:])))
        else:
            checks.append(("=", parse_semver(tok)))

    if v[3] and not any(t[3] and t[:3] == v[:3] for _, t in checks):
        return False

    kv = _sort_key(v)
    ops = {
        "=": lambda x, y: x == y,
        ">=": lambda x, y: x >= y,
        "<=": lambda x, y: x <= y,
        ">": lambda x, y: x > y,
        "<": lambda x, y: x < y,
    }
    return all(ops[op](kv, _sort_key(t)) for op, t in checks)
