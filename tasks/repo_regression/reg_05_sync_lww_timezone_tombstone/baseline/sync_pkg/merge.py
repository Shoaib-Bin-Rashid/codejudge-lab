from __future__ import annotations

def merge_record(local: dict, remote: dict) -> dict:
    # BUG 1: lexicographic ISO compare fails across timezone offsets
    # BUG 2: equal-timestamp tie does not enforce tombstone dominance
    if remote['updated_at'] > local['updated_at']:
        return dict(remote)
    return dict(local)
