# Task py_19: RFC 9110 HTTP ETag Precondition Evaluator (`If-Match` / `If-None-Match`)

## Problem Statement
Implement:
1. `strong_match(etag_a: str, etag_b: str) -> bool`: per RFC 9110 Section 8.8.3.2, returns `True` ONLY when BOTH ETags are **strong** (do NOT start with `W/`) AND their opaque tags match byte-for-byte.
2. `weak_match(etag_a: str, etag_b: str) -> bool`: strips optional `W/` prefix from both and compares opaque tags byte-for-byte.
3. `evaluate_preconditions(method: str, current_etag: str | None, if_match: str | None = None, if_none_match: str | None = None) -> int`:
   - Returns `200` (proceed), `304` (Not Modified), or `412` (Precondition Failed).
   - **`If-Match` (evaluated FIRST, uses STRONG comparison):**
     - If `if_match` is `"*"`: fails with `412` if `current_etag is None`.
     - Otherwise split comma-separated header ETags (respecting quotes!); if `current_etag is None` or NO tag passes `strong_match(tag, current_etag)`, return `412`! (Note: a weak ETag `W/"v1"` MUST FAIL `If-Match`!)
   - **`If-None-Match` (evaluated SECOND, uses WEAK comparison):**
     - Matches if `if_none_match` is `"*"` (when `current_etag is not None`) OR any header ETag passes `weak_match(tag, current_etag)`.
     - If matched: return `304` for safe methods (`GET`, `HEAD`), or `412` for unsafe methods (`PUT`, `POST`, `PATCH`, `DELETE`).
