# Task ts_06: Tamper-Checked Opaque Pagination Cursor Codec (TypeScript)

## Problem Statement
Implement:
- `encodeCursor(payload: CursorPayload, secret: string): string`
- `decodeCursor(token: string, secret: string, expectedSortKey: string): CursorPayload`
Where `CursorPayload = { id: string; sortKey: string; sortValue: string }`.

## Requirements
1. Encode payload as Base64URL (`+`->`-`, `/`->`_`, no `=`) paired with an HMAC-SHA256 Base64URL signature (`<bodyB64>.<sigB64>`).
2. `decodeCursor` MUST verify the HMAC using **constant-time comparison** (`crypto.timingSafeEqual`).
3. Reject malformed tokens, wrong secret, tampered payload, or mismatched `payload.sortKey !== expectedSortKey` by throwing `Error`.
