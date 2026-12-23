def keyset_page(rows: list[dict], after_id: int | None, limit: int) -> tuple[list[dict], int | None]:
    if limit <= 0: raise ValueError('limit must be positive')
    ordered = sorted(rows, key=lambda r: r['id'])
    filtered = [r for r in ordered if after_id is None or r['id'] > after_id]
    page = filtered[:limit]
    nxt = page[-1]['id'] if len(filtered) > limit else None
    return page, nxt
