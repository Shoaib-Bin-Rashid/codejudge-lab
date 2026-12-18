from __future__ import annotations


def _split_etag_list(header: str) -> list[str]:
    out: list[str] = []
    cur: list[str] = []
    in_quotes = False
    for ch in header:
        if ch == '"':
            in_quotes = not in_quotes
            cur.append(ch)
        elif ch == "," and not in_quotes:
            tok = "".join(cur).strip()
            if tok:
                out.append(tok)
            cur = []
        else:
            cur.append(ch)
    tail = "".join(cur).strip()
    if tail:
        out.append(tail)
    return out


def _norm(tag: str) -> tuple[bool, str] | None:
    t = tag.strip()
    weak = False
    if t.startswith("W/"):
        weak = True
        t = t[2:]
    if len(t) >= 2 and t[0] == '"' and t[-1] == '"' and '"' not in t[1:-1]:
        return weak, t
    return None


def strong_match(etag_a: str, etag_b: str) -> bool:
    a, b = _norm(etag_a), _norm(etag_b)
    return a is not None and b is not None and not a[0] and not b[0] and a[1] == b[1]


def weak_match(etag_a: str, etag_b: str) -> bool:
    a, b = _norm(etag_a), _norm(etag_b)
    return a is not None and b is not None and a[1] == b[1]


def evaluate_preconditions(
    method: str,
    current_etag: str | None,
    if_match: str | None = None,
    if_none_match: str | None = None,
) -> int:
    if if_match is not None:
        if if_match.strip() == "*":
            if current_etag is None:
                return 412
        else:
            if current_etag is None or not any(strong_match(x, current_etag) for x in _split_etag_list(if_match)):
                return 412

    if if_none_match is not None:
        hit = (
            (current_etag is not None)
            if if_none_match.strip() == "*"
            else (
                current_etag is not None
                and any(weak_match(x, current_etag) for x in _split_etag_list(if_none_match))
            )
        )
        if hit:
            return 304 if method.upper() in {"GET", "HEAD"} else 412

    return 200
