# Task ts_01: LWW Offline Sync Merger with Numeric Epoch Parsing (TypeScript)

## Problem Statement
Implement and export (named export) `mergeLwwRecords(local: readonly SyncRecord[], remote: readonly SyncRecord[]): SyncRecord[]`:
- All records from both lists are grouped by `id`; the output contains exactly one record per distinct `id`, the winner of that group. A record with the larger epoch timestamp wins, whichever list it came from.
- Each `SyncRecord` has `{ id: string; payload: string; updatedAtIso: string; deleted: boolean; revisionId: string }`.
- Compare timestamps strictly using **numeric epoch milliseconds (`Date.parse(updatedAtIso)`)**, NEVER raw lexicographic ISO string comparison (which fails across timezone offsets like `+06:00` vs `Z`!).
- Throw `Error` if any record in either list has an unparseable `updatedAtIso` (`Number.isNaN(Date.parse(...))`), even when its `id` has no competing record.
- On exact timestamp tie: `deleted: true` dominates `deleted: false`; if still tied, lexicographically larger `revisionId` wins (plain `>` string comparison).
- Output must be sorted by `id` ascending (plain `<` string comparison) and never mutate inputs. Every returned record must be a new object (a copy), never the same object reference as an input record. Two empty lists return `[]`.

## Examples
- `local = [{ id: "b", ... }]`, `remote = [{ id: "a", ... }]` -> output ids `["a", "b"]`.
- Same `id`, `"2026-06-01T10:00:00+06:00"` (= 04:00Z) vs `"2026-06-01T05:00:00Z"` -> the `05:00:00Z` record wins.
- Same `id`, `"2026-06-01T12:00:00+06:00"` with `deleted: false` vs `"2026-06-01T06:00:00Z"` with `deleted: true` (same instant) -> the `deleted: true` record wins, in either argument order.
