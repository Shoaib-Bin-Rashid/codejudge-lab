# Task `ts_13_optimistic_concurrency_ledger`: Optimistic Concurrency Control (OCC) Multi-Key Store

## Problem Statement
Implement and export (named export) `class OCCStore<T>` (constructor takes no arguments), a strictly typed multi-key versioned store supporting compare-and-swap (`put`, `remove`) and atomic all-or-nothing multi-key `commitBatch` transactions with monotonic tombstone versioning.

## Functional Requirements
0. **API (no method throws on a version conflict; conflicts are reported in the return value):**
   - `put(key: string, value: T, expectedVersion: number): { ok: true; version: number } | { ok: false }`
   - `remove(key: string, expectedVersion: number): { ok: true; version: number } | { ok: false }`
   - `commitBatch(ops: readonly BatchOp<T>[]): { ok: true; versions: Record<string, number> } | { ok: false; conflictKey: string }` (`BatchOp<T>` is the union given in item 2)
   - `get(key: string): { value: T; version: number } | null` and `versionOf(key: string): number`
   - On success `put`/`remove` return the key's new version; on a failed precondition they return exactly `{ ok: false }` (no other properties) and leave the store unchanged. Returned objects contain only the properties shown.
1. **Versioning & Tombstone Semantics:**
   - A key that has never existed has version `0` and `deleted: false` (`get(key)` returns `null`).
   - Creating a new key requires `expectedVersion === 0`; on success its version becomes `1`.
   - Updating an existing live key at version `v` requires `expectedVersion === v`; on success its version becomes `v + 1`.
   - `remove(key, expectedVersion)` requires `expectedVersion === currentVersion` (and key must currently be live); on success it marks the key as a tombstone with version `currentVersion + 1` (never resets version to `0`!).
   - Re-creating a tombstoned key at tombstone version `v` requires `expectedVersion === v` (NOT `0`!), transitioning to live at version `v + 1`. This prevents stale writers with `expectedVersion = 0` or `1` from silently resurrecting deleted records.
2. **Atomic `commitBatch(ops)`:**
   - Accepts an array of `{ op: "put"; key: string; value: T; expectedVersion: number } | { op: "remove"; key: string; expectedVersion: number }`.
   - Reject duplicate keys within the same batch (`{ ok: false, conflictKey: key }`) without mutating any state.
   - Validate **all** preconditions before applying **any** mutation: if any op conflicts, return `{ ok: false, conflictKey }` and leave the entire store bit-for-bit unchanged. Each op has the same precondition as the corresponding single `put`/`remove`, checked against the store state before the batch. `conflictKey` is the key of the first op, in array order, that repeats an earlier op's key or fails its precondition.
   - On success, apply all ops atomically and return `{ ok: true, versions: Record<string, number> }` mapping each touched key to its new version.
3. `get(key)` returns `{ value: T; version: number } | null` for live keys (returns `null` for missing or tombstoned keys). `versionOf(key)` returns the current monotonic version (`0` if never existed, or latest live/tombstone version).

## Example
`const s = new OCCStore<string>();`
- `s.put("k", "a", 0)` -> `{ ok: true, version: 1 }`; `s.put("k", "b", 0)` -> `{ ok: false }`; `s.remove("k", 1)` -> `{ ok: true, version: 2 }`; `s.get("k")` -> `null`; `s.versionOf("k")` -> `2`; `s.remove("k", 2)` -> `{ ok: false }`.
- `s.put("k", "c", 0)` -> `{ ok: false }`; `s.put("k", "c", 2)` -> `{ ok: true, version: 3 }`; `s.get("k")` -> `{ value: "c", version: 3 }`.
- `s.commitBatch([{ op: "put", key: "k", value: "d", expectedVersion: 3 }, { op: "remove", key: "z", expectedVersion: 0 }])` -> `{ ok: false, conflictKey: "z" }` and `s.get("k")` is still `{ value: "c", version: 3 }`.
- `s.commitBatch([{ op: "put", key: "k", value: "d", expectedVersion: 3 }, { op: "put", key: "n", value: "x", expectedVersion: 0 }])` -> `{ ok: true, versions: { k: 4, n: 1 } }`.
