# Failure Analysis — `ts_13_optimistic_concurrency_ledger`

## Defect Summary
`candidates/flawed_subtle.ts` passes the basic single-key tests (`4/8` tests pass), yet breaks two consistency invariants:
1. **Tombstone Version Reset (Zombie Resurrection):** `store.delete(key)` resets `versionOf(key)` to `0`, allowing a delayed client sending `put(key, stale, expectedVersion=0)` to silently resurrect a deleted record.
2. **Non-Atomic Partial Batch Commit:** Applying `put()` eagerly inside the loop before validating subsequent keys leaves `src` debited (`60`) even though `dst` conflicted (`expectedVersion=99`), causing silent ledger money loss.

## Failing Benchmark Tests
- `rejects duplicate keys inside a single batch`
- `preserves monotonic tombstone version after remove so stale version=0 cannot resurrect key`
- `rolls back entire batch cleanly when a later key fails CAS`
- `rejects double remove on an already-tombstoned key`
