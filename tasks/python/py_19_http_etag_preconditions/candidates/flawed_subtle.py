from __future__ import annotations


def strong_match(etag_a: str, etag_b: str) -> bool:
    # Subtle RFC 9110 bug: strips W/ before comparing, allowing weak ETags to pass strong If-Match!
    return etag_a.strip().removeprefix("W/") == etag_b.strip().removeprefix("W/")


def weak_match(etag_a: str, etag_b: str) -> bool:
    return strong_match(etag_a, etag_b)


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
        elif current_etag is None or not any(strong_match(t, current_etag) for t in if_match.split(",")):
            return 412

    if if_none_match is not None:
        matched = False
        if if_none_match.strip() == "*":
            matched = current_etag is not None
        elif current_etag is not None:
            matched = any(weak_match(t, current_etag) for t in if_none_match.split(","))
        if matched:
            # Subtle bug 2: always returns 304 even on unsafe PUT/DELETE instead of 412!
            return 304
    return 200
