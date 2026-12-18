from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
merge_transactions = mod.merge_transactions


def _tx(tid: str, key: str, amount: int, ts: int, deleted: bool = False) -> dict:
    return {
        "id": tid,
        "idempotency_key": key,
        "amount_minor": amount,
        "updated_at_ms": ts,
        "deleted": deleted,
    }


def test_basic_insert_and_sort():
    res = merge_transactions([_tx("tx_2", "k2", 500, 1000)], [_tx("tx_1", "k1", 300, 1100)])
    assert [r["id"] for r in res["records"]] == ["tx_1", "tx_2"]
    assert res["inserted"] == 1
    assert res["updated"] == 0


def test_idempotent_retry_skipped():
    existing = [_tx("tx_1", "k1", 500, 1000)]
    incoming = [_tx("tx_1", "k1", 500, 1000)]
    res = merge_transactions(existing, incoming)
    assert len(res["records"]) == 1
    assert res["skipped_duplicates"] == 1
    assert res["updated"] == 0


def test_duplicate_within_same_incoming_batch():
    res = merge_transactions([], [_tx("tx_1", "k1", 250, 1000), _tx("tx_1", "k1", 250, 1000)])
    assert len(res["records"]) == 1
    assert res["inserted"] == 1
    assert res["skipped_duplicates"] == 1


def test_same_amount_and_timestamp_distinct_keys_preserved():
    # Critical edge case: two legitimate identical purchases at the same millisecond
    existing = [_tx("tx_1", "k1", 450, 2000)]
    incoming = [_tx("tx_2", "k2", 450, 2000)]
    res = merge_transactions(existing, incoming)
    assert len(res["records"]) == 2
    assert res["inserted"] == 1
    assert res["skipped_duplicates"] == 0


def test_newer_update_wins():
    res = merge_transactions([_tx("tx_1", "k1", 500, 1000)], [_tx("tx_1", "k2", 750, 2000)])
    assert res["records"][0]["amount_minor"] == 750
    assert res["updated"] == 1


def test_stale_update_ignored():
    res = merge_transactions([_tx("tx_1", "k2", 750, 2000)], [_tx("tx_1", "k1", 500, 1000)])
    assert res["records"][0]["amount_minor"] == 750
    assert res["stale_ignored"] == 1
    assert res["updated"] == 0


def test_tie_tombstone_dominates_active():
    res = merge_transactions(
        [_tx("tx_1", "k_z", 500, 3000, deleted=False)],
        [_tx("tx_1", "k_a", 500, 3000, deleted=True)],
    )
    assert res["records"][0]["deleted"] is True
    assert res["updated"] == 1

    res2 = merge_transactions(
        [_tx("tx_1", "k_a", 500, 3000, deleted=True)],
        [_tx("tx_1", "k_z", 500, 3000, deleted=False)],
    )
    assert res2["records"][0]["deleted"] is True
    assert res2["stale_ignored"] == 1


def test_tie_same_deleted_uses_lexicographic_key():
    res = merge_transactions([_tx("tx_1", "k_a", 100, 3000)], [_tx("tx_1", "k_b", 200, 3000)])
    assert res["records"][0]["amount_minor"] == 200
    assert res["updated"] == 1


def test_inputs_not_mutated():
    e = [_tx("tx_1", "k1", 100, 1000)]
    inc = [_tx("tx_1", "k2", 200, 2000)]
    res = merge_transactions(e, inc)
    res["records"][0]["amount_minor"] = 9999
    assert e[0]["amount_minor"] == 100
    assert inc[0]["amount_minor"] == 200
