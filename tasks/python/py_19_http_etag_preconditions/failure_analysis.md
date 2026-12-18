# Failure Analysis — py_19_http_etag_preconditions

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Strips `W/` inside `strong_match()`, permitting weak ETags to bypass optimistic concurrency control (`If-Match`) on `PUT`/`PATCH`.
2. Returns `304 Not Modified` on unsafe `PUT` requests matching `If-None-Match` instead of `412 Precondition Failed`.
3. Uses naive `.split(",")`, breaking quoted ETags containing commas like `"a,b"`.

## Why Naive Tests Miss It
- Basic strong-match GET/PUT tests and `*` checks pass (`4/8` tests pass).

## Failing Benchmark Tests
- `test_strong_rejects_weak_etags`
- `test_if_match_rejects_weak_etag_with_412`
- `test_if_none_match_returns_304_on_get_and_412_on_put`
- `test_etag_containing_comma_inside_quotes`

## Engineering Fix
Distinguish weak (`W/`) vs. strong ETags strictly per RFC 9110, parse quoted ETag lists without splitting inside quotes, and return `412` for unsafe methods on `If-None-Match`.
