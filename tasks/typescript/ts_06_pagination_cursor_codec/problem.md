# Task ts_06: Tamper-Checked Opaque Pagination Cursor Codec (TypeScript)

## Problem Statement
Implement and export (named exports), using Node's built-in `node:crypto`:
- `encodeCursor(payload: CursorPayload, secret: string): string`
- `decodeCursor(token: string, secret: string, expectedSortKey: string): CursorPayload`
Where `CursorPayload = { id: string; sortKey: string; sortValue: string }`.

## Requirements
1. Encode payload as Base64URL (`+`->`-`, `/`->`_`, no `=`) paired with an HMAC-SHA256 Base64URL signature (`<bodyB64>.<sigB64>`): `bodyB64` is the Base64URL of the UTF-8 JSON text of `{ id, sortKey, sortValue }`, and `sigB64` is the Base64URL of `HMAC-SHA256(key = secret, message = bodyB64)`. The token contains exactly one `.` and none of `+`, `/`, `=`.
2. `decodeCursor` MUST verify the HMAC using **constant-time comparison** (`crypto.timingSafeEqual`).
3. Reject malformed tokens (not exactly two non-empty `.`-separated parts, e.g. `"not-a-valid-token"` or `"a.b.c"`), wrong secret, tampered payload, truncated or altered signature, a signed body that is not a JSON object with string `id`, `sortKey` and `sortValue`, or mismatched `payload.sortKey !== expectedSortKey` by throwing `Error`.
4. Both functions throw `Error` when `secret` is the empty string.
5. On success `decodeCursor` returns an object equal to `{ id, sortKey, sortValue }` of the encoded payload.

## Example
`const tok = encodeCursor({ id: "row_42", sortKey: "created_at", sortValue: "2026-12-01T00:00:00Z" }, "s3cret")`:
- `decodeCursor(tok, "s3cret", "created_at")` -> `{ id: "row_42", sortKey: "created_at", sortValue: "2026-12-01T00:00:00Z" }`.
- `decodeCursor(tok, "s3cret", "price")`, `decodeCursor(tok, "other", "created_at")`, `decodeCursor(tok.slice(0, -4), "s3cret", "created_at")` and `encodeCursor(payload, "")` all throw.
