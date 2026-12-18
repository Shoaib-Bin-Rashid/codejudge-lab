# Evaluation Rubric — `ts_13_optimistic_concurrency_ledger`

| Criterion | Weight | Pass Criteria | Fail-Closed Trigger |
| :--- | :---: | :--- | :--- |
| Strict CAS Version Fencing | 20% | Creates at version `0 -> 1`, updates at `v -> v+1`, rejects mismatched `expectedVersion` | Overwriting without checking `expectedVersion` |
| Monotonic Tombstone Preservation | 35% | `remove()` increments version to `v+1` as tombstone; stale `expectedVersion=0` cannot resurrect key | Hard-deleting map entry and resetting version back to `0` |
| All-or-Nothing Atomic `commitBatch` | 35% | Pre-validates all ops & duplicate keys before mutating any state | Partial writes persisted when a later op in the batch conflicts |
| TypeScript Strictness | 10% | `strict: true`, zero `any`, clean discriminated union results | Unsafe `any` casts or unhandled union branches |

## Verdict Policy
- Partial batch mutation on conflict OR tombstone version reset caps the score at `<= 35/100` (`FAIL`).
