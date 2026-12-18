from __future__ import annotations


def merge_transactions(existing: list[dict], incoming: list[dict]) -> dict:
    by_id: dict[str, dict] = {}
    seen_keys: set[str] = set()

    for rec in existing:
        copy = dict(rec)
        by_id[copy["id"]] = copy
        seen_keys.add(copy["idempotency_key"])

    inserted = 0
    updated = 0
    skipped_duplicates = 0
    stale_ignored = 0

    for raw in incoming:
        rec = dict(raw)
        key = rec["idempotency_key"]
        if key in seen_keys:
            skipped_duplicates += 1
            continue
        seen_keys.add(key)

        tid = rec["id"]
        if tid not in by_id:
            by_id[tid] = rec
            inserted += 1
            continue

        cur = by_id[tid]
        inc_ts = rec["updated_at_ms"]
        cur_ts = cur["updated_at_ms"]

        if inc_ts > cur_ts:
            by_id[tid] = rec
            updated += 1
        elif inc_ts < cur_ts:
            stale_ignored += 1
        else:
            inc_del = bool(rec.get("deleted", False))
            cur_del = bool(cur.get("deleted", False))
            if inc_del and not cur_del:
                by_id[tid] = rec
                updated += 1
            elif cur_del and not inc_del:
                stale_ignored += 1
            elif key > cur["idempotency_key"]:
                by_id[tid] = rec
                updated += 1
            else:
                stale_ignored += 1

    ordered = [by_id[k] for k in sorted(by_id)]
    return {
        "records": ordered,
        "inserted": inserted,
        "updated": updated,
        "skipped_duplicates": skipped_duplicates,
        "stale_ignored": stale_ignored,
    }
