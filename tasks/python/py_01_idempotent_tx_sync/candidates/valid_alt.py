from __future__ import annotations

from copy import deepcopy


def _wins_tie(incoming: dict, current: dict) -> bool:
    inc_rank = (1 if incoming.get("deleted", False) else 0, incoming["idempotency_key"])
    cur_rank = (1 if current.get("deleted", False) else 0, current["idempotency_key"])
    return inc_rank > cur_rank


def merge_transactions(existing: list[dict], incoming: list[dict]) -> dict:
    store = {item["id"]: deepcopy(item) for item in existing}
    processed_keys = {item["idempotency_key"] for item in existing}
    counters = {"inserted": 0, "updated": 0, "skipped_duplicates": 0, "stale_ignored": 0}

    for candidate in incoming:
        key = candidate["idempotency_key"]
        if key in processed_keys:
            counters["skipped_duplicates"] += 1
            continue
        processed_keys.add(key)

        tid = candidate["id"]
        cloned = deepcopy(candidate)
        if tid not in store:
            store[tid] = cloned
            counters["inserted"] += 1
            continue

        current = store[tid]
        if cloned["updated_at_ms"] > current["updated_at_ms"]:
            store[tid] = cloned
            counters["updated"] += 1
        elif cloned["updated_at_ms"] == current["updated_at_ms"] and _wins_tie(cloned, current):
            store[tid] = cloned
            counters["updated"] += 1
        else:
            counters["stale_ignored"] += 1

    return {
        "records": [store[k] for k in sorted(store.keys())],
        **counters,
    }
