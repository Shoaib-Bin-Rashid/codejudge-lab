# Task ts_08: Timestamped Webhook HMAC Verifier with Replay Defense (TypeScript)

## Problem Statement
Implement `verifyWebhookSignature(payload: string, sigHeader: string, secret: string, nowSec: number, toleranceSec: number): boolean`:
- Header format: `t=<unix_sec>,v1=<hex_hmac_sha256>` (may contain multiple `v1=` signatures for key rotation!).
- Signed message format: `${t}.${payload}`.
- Returns `true` ONLY when:
  1. `secret` is non-empty and `toleranceSec >= 0`.
  2. Valid integer timestamp `t` exists AND `Math.abs(nowSec - t) <= toleranceSec` (blocks both stale replays AND far-future forged timestamps!).
  3. At least one `v1=<hex>` signature matches `HMAC-SHA256(secret, "${t}.${payload}")` using `crypto.timingSafeEqual` over equal-length buffers.
