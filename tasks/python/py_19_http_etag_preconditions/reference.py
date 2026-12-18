from __future__ import annotations

import re

_ETAG_RE = re.compile(r'(W/)?"[^"]*"')


def _parse_etag(raw: str) -> tuple[bool, str] | None:
    s = raw.strip()
    if s.startswith('W/"') and s.endswith('"') and len(s) >= 4:
        return (True, s[2:])
    if s.startswith('"') and s.endswith('"') and len(s) >= 2:
        return (False, s)
    return None


def strong_match(etag_a: str, etag_b: str) -> bool:
    pa, pb = _parse_etag(etag_a), _parse_etag(etag_b)
    if pa is None or pb is None:
        return False
    return (not pa[0]) and (not pb[0]) and pa[1] == pb[1]


def weak_match(etag_a: str, etag_b: str) -> bool:
    pa, pb = _parse_etag(etag_a), _parse_etag(etag_b)
    if pa is None or pb is None:
        return False
    return pa[1] == pb[1]


def _extract_tags(header: str) -> list[str]:
    return [m.group(0) for m in _ETAG_RE.finditer(header)]


def evaluate_preconditions(
    method: str,
    current_etag: str | None,
    if_match: str | None = None,
    if_none_match: str | None = None,
) -> int:
    m = method.upper()
    if if_match is not None:
        hdr = if_match.strip()
        if hdr == "*":
            if current_etag is None:
                return 412
        else:
            tags = _extract_tags(hdr)
            if current_etag is None or not any(strong_match(t, current_etag) for t in tags):
                return 412

    if if_none_match is not None:
        hdr = if_none_match.strip()
        matched = False
        if hdr == "*":
            matched = current_etag is not None
        elif current_etag is not None:
            tags = _extract_tags(hdr)
            matched = any(weak_match(t, current_etag) for t in tags)
        if matched:
            return 304 if m in ("GET", "HEAD") else 412

    return 200
