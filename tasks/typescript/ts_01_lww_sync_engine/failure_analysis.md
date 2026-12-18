# Failure Analysis — ts_01_lww_sync_engine

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
Compares `r.updatedAtIso > cur.updatedAtIso` as raw strings and omits equal-timestamp tombstone dominance.

## Why Naive Tests Miss It
- Whenever all test fixtures use UTC `Z` timestamps with equal length, string comparison coincides with chronological order (`5/8` tests pass).

## Failing Benchmark Tests
- `compares timestamps across timezone offsets numerically, not lexicographically` (`10:00+06:00` = `04:00Z` wrongly beats `05:00Z`)
- `enforces tombstone dominance on equal instant across different timezone formats`
- `breaks exact ties with same deleted flag by revisionId`

## Engineering Fix
Parse every timestamp via `Date.parse()` (rejecting `NaN`) and enforce total ordering `(epochMs, deleted, revisionId)`.
