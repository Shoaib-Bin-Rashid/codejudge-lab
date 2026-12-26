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
   and MUST BOTH be preserved (zero silent data loss). An incoming record whose `id` is not yet present
   (and whose `idempotency_key` is new) is added as a new record (`inserted += 1`).
3. **Last-Write-Wins (LWW) Updates:** When an incoming record has an existing `id` and a **new** `idempotency_key`:
   - If `incoming.updated_at_ms > current.updated_at_ms`, accept the update (`updated += 1`).
   - If `incoming.updated_at_ms < current.updated_at_ms`, ignore the stale write (`stale_ignored += 1`).
   - If `incoming.updated_at_ms == current.updated_at_ms`: **tombstone (`deleted=True`) dominates** active records;
     if both have the same `deleted` status, lexicographically larger `idempotency_key` wins deterministically.
     If the incoming record wins the tie it replaces the current record (`updated += 1`); otherwise the
     current record is kept (`stale_ignored += 1`).
   - An accepted update replaces the whole stored record with the incoming record (no field-level merge).
     Tombstoned records stay in the output with `deleted=True`; they are not removed.
4. **Immutability:** Neither `existing` nor `incoming` input lists/dicts may be mutated in place.
   The dicts in the returned `records` MUST be copies: mutating a returned record must not change any input dict.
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
   Every incoming record increments exactly one of the four counters. Records in `existing` are taken as
   the current state (unique `id`s) and are not counted. `incoming` is processed in list order.

## Example
```python
existing = [{"id": "tx_2", "idempotency_key": "k2", "amount_minor": 500, "updated_at_ms": 1000, "deleted": False}]
incoming = [
    {"id": "tx_1", "idempotency_key": "k1", "amount_minor": 300, "updated_at_ms": 1100, "deleted": False},  # inserted
    {"id": "tx_2", "idempotency_key": "k3", "amount_minor": 900, "updated_at_ms": 2000, "deleted": False},  # updated
    {"id": "tx_2", "idempotency_key": "k3", "amount_minor": 900, "updated_at_ms": 2000, "deleted": False},  # duplicate key
    {"id": "tx_2", "idempotency_key": "k4", "amount_minor": 100, "updated_at_ms": 1500, "deleted": False},  # stale
]
merge_transactions(existing, incoming)
# {"records": [<tx_1 with k1, 300>, <tx_2 with k3, 900>],
#  "inserted": 1, "updated": 1, "skipped_duplicates": 1, "stale_ignored": 1}
```
