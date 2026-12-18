# Task py_01: Idempotent Offline Transaction Sync Merger

## Problem Statement
An offline-first personal finance application syncs client transaction events to a central ledger.
Devices may retry the same event multiple times due to flaky mobile networks, or two devices may edit
the same transaction offline.

Implement `merge_transactions(existing: list[dict], incoming: list[dict]) -> dict` where each
transaction record has:
- `id` (str): unique transaction identifier
- `idempotency_key` (str): unique client submission token for a specific write operation
- `amount_minor` (int): exact integer minor units (e.g., cents/paisa)
- `updated_at_ms` (int): monotonic server/client UTC epoch in milliseconds
- `deleted` (bool): soft-delete tombstone flag

## Requirements & Edge Cases
1. **Idempotent Retry Deduplication:** If an incoming record shares an `idempotency_key` already seen
   in `existing` (or earlier in `incoming`), it MUST be treated as a duplicate retry (`skipped_duplicates += 1`)
   and MUST NOT overwrite newer state or create a duplicate transaction, even if fields differ slightly on stale retry.
2. **Same-Amount Distinct Transactions:** Two records with identical `(amount_minor, updated_at_ms)`
   but **different** `id` and `idempotency_key` are DISTINCT transactions (e.g., buying two coffees back-to-back)
   and MUST BOTH be preserved (zero silent data loss).
3. **Last-Write-Wins (LWW) Updates:** When an incoming record has an existing `id` and a **new** `idempotency_key`:
   - If `incoming.updated_at_ms > current.updated_at_ms`, accept the update (`updated += 1`).
   - If `incoming.updated_at_ms < current.updated_at_ms`, ignore the stale write (`stale_ignored += 1`).
   - If `incoming.updated_at_ms == current.updated_at_ms`: **tombstone (`deleted=True`) dominates** active records;
     if both have the same `deleted` status, lexicographically larger `idempotency_key` wins deterministically.
4. **Immutability:** Neither `existing` nor `incoming` input lists/dicts may be mutated in place.
5. **Return Value:**
   ```python
   {
       "records": list[dict],          # sorted by id ascending
       "inserted": int,
       "updated": int,
       "skipped_duplicates": int,
       "stale_ignored": int,
   }
   ```
