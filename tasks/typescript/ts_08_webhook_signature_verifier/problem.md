# Task ts_08: Timestamped Webhook HMAC Verifier with Replay Defense (TypeScript)

## Problem Statement
Implement and export (named export) `verifyWebhookSignature(payload: string, sigHeader: string, secret: string, nowSec: number, toleranceSec: number): boolean`, using Node's built-in `node:crypto`. It never throws; every failure returns `false`:
- Header format: comma-separated `key=value` items, `t=<unix_sec>,v1=<hex_hmac_sha256>` (may contain multiple `v1=` signatures for key rotation!). A `v1` value is 64 hex characters (case-insensitive); a `v1` item that is malformed or does not verify is skipped; it does not invalidate the others.
- Signed message format: `${t}.${payload}` (UTF-8), where `t` is the timestamp from the header.
- Returns `true` ONLY when:
  1. `secret` is non-empty and `toleranceSec >= 0`.
  2. Valid integer timestamp `t` exists (its value consists of decimal digits only: `1000.5`, `-5`, `1e3` or an empty value are invalid) AND `Math.abs(nowSec - t) <= toleranceSec` (the boundary is inclusive; blocks both stale replays AND far-future forged timestamps!).
  3. At least one `v1=<hex>` signature matches `HMAC-SHA256(secret, "${t}.${payload}")` using `crypto.timingSafeEqual` over equal-length buffers.

## Examples
With `payload = "hello"`, `secret = "s3cret"` and `sig = "631e2ceef2602578ec0400d273f1b33982051149545b9d281afa84740509f6f1"` (= hex `HMAC-SHA256("s3cret", "1000.hello")`):
- `verifyWebhookSignature("hello", "t=1000,v1=" + sig, "s3cret", 1300, 300)` -> `true` (difference equals the tolerance).
- Same call with `nowSec = 1301`, or `nowSec = 699`, or `secret = ""`, or `payload = "hellO"` -> `false`.
- `"t=1000,v1=" + "0".repeat(64) + ",v1=" + sig` with `nowSec = 1010` -> `true`.
