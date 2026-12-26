from __future__ import annotations

def merge_record(local: dict, remote: dict) -> dict:
    if remote['updated_at'] > local['updated_at']:
        return dict(remote)
    return dict(local)
