# Task `ts_13_optimistic_concurrency_ledger`: Optimistic Concurrency Control (OCC) Multi-Key Store

## Problem Statement
Implement `OCCStore<T>`, a strictly typed multi-key versioned store supporting compare-and-swap (`put`, `remove`) and atomic all-or-nothing multi-key `commitBatch` transactions with monotonic tombstone versioning.

## Functional Requirements
1. **Versioning & Tombstone Semantics:**
   - A key that has never existed has version `0` and `deleted: false` (`get(key)` returns `null`).
   - Creating a new key requires `expectedVersion === 0`; on success its version becomes `1`.
   - Updating an existing live key at version `v` requires `expectedVersion === v`; on success its version becomes `v + 1`.
   - `remove(key, expectedVersion)` requires `expectedVersion === currentVersion` (and key must currently be live); on success it marks the key as a tombstone with version `currentVersion + 1` (never resets version to `0`!).
   - Re-creating a tombstoned key at tombstone version `v` requires `expectedVersion === v` (NOT `0`!), transitioning to live at version `v + 1`. This prevents stale writers with `expectedVersion = 0` or `1` from silently resurrecting deleted records.
2. **Atomic `commitBatch(ops)`:**
   - Accepts an array of `{ op: "put"; key: string; value: T; expectedVersion: number } | { op: "remove"; key: string; expectedVersion: number }`.
   - Reject duplicate keys within the same batch (`{ ok: false, conflictKey: key }`) without mutating any state.
   - Validate **all** preconditions before applying **any** mutation: if any op conflicts, return `{ ok: false, conflictKey }` and leave the entire store bit-for-bit unchanged.
   - On success, apply all ops atomically and return `{ ok: true, versions: Record<string, number> }` mapping each touched key to its new version.
3. `get(key)` returns `{ value: T; version: number } | null` for live keys (returns `null` for missing or tombstoned keys). `versionOf(key)` returns the current monotonic version (`0` if never existed, or latest live/tombstone version).
