# Failure Analysis — py_01_idempotent_tx_sync

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
The flawed implementation attempts to deduplicate incoming sync events using a content-signature heuristic `(amount_minor, updated_at_ms)` instead of the explicit `idempotency_key`, and resolves timestamp ties via `>=` instead of tombstone dominance.

## Why Naive Tests Miss It
- Basic single-insert, normal update (`ts2 > ts1`), stale update (`ts2 < ts1`), and exact-payload retry tests all PASS.
- On superficial review, `(amount_minor, updated_at_ms)` looks like a clever duplicate detector.

## Failing Benchmark Tests
1. `test_same_amount_and_timestamp_distinct_keys_preserved`: Two distinct purchases with identical amounts and timestamps are falsely collapsed into one — causing **silent financial data loss**.
2. `test_tie_tombstone_dominates_active`: An active write with the same timestamp overwrites a soft-delete tombstone, **resurrecting deleted transactions**.

## Engineering Fix
Track processed operations strictly by `idempotency_key`, resolve conflicts on `id` via `(updated_at_ms, deleted, idempotency_key)` total ordering, and deep-copy/shallow-copy records to preserve input immutability.
