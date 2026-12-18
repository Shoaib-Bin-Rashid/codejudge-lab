# Failure Analysis — `ts_13_optimistic_concurrency_ledger`

## Defect Summary
`candidates/flawed_subtle.ts` passes basic single-key CRUD, stale `put`, valid batch, and missing-key checks (`5/8 = 62.5%`), yet breaks two distributed-systems consistency invariants:
1. **Tombstone Version Reset (Zombie Resurrection):** `store.delete(key)` resets `versionOf(key)` to `0`, allowing a delayed client sending `put(key, stale, expectedVersion=0)` to silently resurrect a deleted record.
2. **Non-Atomic Partial Batch Commit:** Applying `put()` eagerly inside the loop before validating subsequent keys leaves `src` debited (`60`) even though `dst` conflicted (`expectedVersion=99`), causing silent ledger money loss.

## Failing Benchmark Tests & Remediation
Caught deterministically by `preserves monotonic tombstone version after remove...`, `rolls back entire batch cleanly...`, and `rejects duplicate keys inside a single batch`.
