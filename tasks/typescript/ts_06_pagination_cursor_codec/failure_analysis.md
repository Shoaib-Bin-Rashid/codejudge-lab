# Failure Analysis — ts_06_pagination_cursor_codec

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
Base64URL-encodes the JSON payload with no HMAC signature and ignores both `secret` and `expectedSortKey` on decode.

## Why Naive Tests Miss It
- Basic round-trip encoding/decoding and URL-safety checks pass (`4/8` tests pass).

## Failing Benchmark Tests
- `rejects wrong secret`
- `rejects tampered payload`
- `rejects cursor replayed against a different sortKey`
- `rejects empty secret`

## Engineering Fix
Append a Base64URL HMAC-SHA256 tag (`<bodyB64>.<sigB64>`), verify length + `timingSafeEqual`, and assert `payload.sortKey === expectedSortKey`.
