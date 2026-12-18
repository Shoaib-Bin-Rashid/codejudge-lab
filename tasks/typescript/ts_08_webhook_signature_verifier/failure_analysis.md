# Failure Analysis — ts_08_webhook_signature_verifier

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
1. Checks only `nowSec - ts > toleranceSec`, accepting far-future timestamps (`t = 2000` when `now = 1000`).
2. Keeps only the first `v1=` token in a map, breaking zero-downtime key rotation when two `v1=` signatures are sent.
3. Accepts floating-point timestamp strings (`1000.5`) via `Number()`.

## Why Naive Tests Miss It
- Basic valid, stale replay, tampered body, and wrong secret checks all pass (`5/8` tests pass).

## Failing Benchmark Tests
- `rejects far-future timestamp beyond tolerance`
- `supports multiple v1 signatures during secret rotation`
- `rejects non-integer timestamp injection like 1000.5`

## Engineering Fix
Collect all valid 64-hex `v1` entries, validate `/^\d+$/` for `t`, enforce `Math.abs(nowSec - ts) <= toleranceSec`, and compare digests with `timingSafeEqual`.
