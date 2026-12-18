# Task ts_01: LWW Offline Sync Merger with Numeric Epoch Parsing (TypeScript)

## Problem Statement
Implement `mergeLwwRecords(local: readonly SyncRecord[], remote: readonly SyncRecord[]): SyncRecord[]`:
- Each `SyncRecord` has `{ id: string; payload: string; updatedAtIso: string; deleted: boolean; revisionId: string }`.
- Compare timestamps strictly using **numeric epoch milliseconds (`Date.parse(updatedAtIso)`)**, NEVER raw lexicographic ISO string comparison (which fails across timezone offsets like `+06:00` vs `Z`!).
- Throw `Error` if any record has an unparseable `updatedAtIso` (`Number.isNaN(Date.parse(...))`).
- On exact timestamp tie: `deleted: true` dominates `deleted: false`; if still tied, lexicographically larger `revisionId` wins.
- Output must be sorted by `id` ascending and never mutate inputs.
