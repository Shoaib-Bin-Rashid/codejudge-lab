from __future__ import annotations


def merge_transactions(existing: list[dict], incoming: list[dict]) -> dict:
    # Subtle AI bug: deduplicates by (amount_minor, updated_at_ms) heuristic instead of
    # idempotency_key, causing legitimate same-amount back-to-back purchases to be dropped,
    # and ignores tombstone dominance on timestamp ties.
    by_id = {rec["id"]: dict(rec) for rec in existing}
    seen_signatures = {(rec["amount_minor"], rec["updated_at_ms"]) for rec in existing}
    inserted = updated = skipped_duplicates = stale_ignored = 0

    for raw in incoming:
        rec = dict(raw)
        sig = (rec["amount_minor"], rec["updated_at_ms"])
        if sig in seen_signatures:
            skipped_duplicates += 1
            continue
        seen_signatures.add(sig)

        tid = rec["id"]
        if tid not in by_id:
            by_id[tid] = rec
            inserted += 1
        elif rec["updated_at_ms"] >= by_id[tid]["updated_at_ms"]:
            by_id[tid] = rec
            updated += 1
        else:
            stale_ignored += 1

    return {
        "records": [by_id[k] for k in sorted(by_id)],
        "inserted": inserted,
        "updated": updated,
        "skipped_duplicates": skipped_duplicates,
        "stale_ignored": stale_ignored,
    }
