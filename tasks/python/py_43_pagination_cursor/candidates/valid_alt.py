def keyset_page(rows: list[dict], after_id: int | None, limit: int) -> tuple[list[dict], int | None]:
    if limit <= 0: raise ValueError('bad limit')
    s = sorted(rows, key=lambda x: x['id'])
    if after_id is not None:
        s = [x for x in s if x['id'] > after_id]
    has_more = len(s) > limit
    out = s[:limit]
    return out, (out[-1]['id'] if has_more and out else None)
