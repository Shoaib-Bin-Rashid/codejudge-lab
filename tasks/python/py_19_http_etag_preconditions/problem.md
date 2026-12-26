# Task py_19: RFC 9110 HTTP ETag Precondition Evaluator (`If-Match` / `If-None-Match`)

## Problem Statement
Implement:
1. `strong_match(etag_a: str, etag_b: str) -> bool`: per RFC 9110 Section 8.8.3.2, returns `True` ONLY when BOTH ETags are **strong** (do NOT start with `W/`) AND their opaque tags match byte-for-byte.
2. `weak_match(etag_a: str, etag_b: str) -> bool`: strips optional `W/` prefix from both and compares opaque tags byte-for-byte.
   An ETag is a double-quoted opaque tag, optionally prefixed with `W/` (`"v1"`, `W/"v1"`). Both functions return a real `bool`.
3. `evaluate_preconditions(method: str, current_etag: str | None, if_match: str | None = None, if_none_match: str | None = None) -> int`:
   - Returns `200` (proceed), `304` (Not Modified), or `412` (Precondition Failed).
   - **`If-Match` (evaluated FIRST, uses STRONG comparison):**
     - If `if_match` is `"*"`: fails with `412` if `current_etag is None`.
     - Otherwise split comma-separated header ETags (respecting quotes!); if `current_etag is None` or NO tag passes `strong_match(tag, current_etag)`, return `412`! (Note: a weak ETag `W/"v1"` MUST FAIL `If-Match`, whether it appears in the header, in `current_etag`, or both!) A comma inside a quoted tag belongs to that tag (`"x", "a,b"` is the two tags `"x"` and `"a,b"`); whitespace around tags is ignored.
     - If `if_match` is `None` or passes, continue with `If-None-Match`.
   - **`If-None-Match` (evaluated SECOND, uses WEAK comparison):**
     - Matches if `if_none_match` is `"*"` (when `current_etag is not None`) OR any header ETag passes `weak_match(tag, current_etag)`.
     - If matched: return `304` for safe methods (`GET`, `HEAD`), or `412` for unsafe methods (`PUT`, `POST`, `PATCH`, `DELETE`).
     - With `current_etag is None`, `If-None-Match` never matches.
   - If neither header causes a failure (including when both are `None`), return `200`.
   - `if_match` and `if_none_match` may be passed by keyword.

## Examples
```python
strong_match('W/"v1"', '"v1"')                                                    # False
weak_match('W/"v1"', '"v1"')                                                      # True
evaluate_preconditions("PUT", '"a,b"', if_match='"x", "a,b"')                     # 200
evaluate_preconditions("PUT", '"v1"', if_match='W/"v1"')                          # 412
evaluate_preconditions("GET", '"v1"', if_none_match='W/"v1"')                     # 304
evaluate_preconditions("DELETE", '"v1"', if_none_match='"x", W/"v1"')             # 412
evaluate_preconditions("PUT", None, if_none_match="*")                            # 200
evaluate_preconditions("GET", '"v2"', if_match='"v1"', if_none_match='"v2"')      # 412 (If-Match fails first)
evaluate_preconditions("GET", '"v2"', if_match='"v2"', if_none_match='"v2"')      # 304
```
