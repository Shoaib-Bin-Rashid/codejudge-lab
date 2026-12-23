def keyset_page(rows: list[dict], after_id: int | None, limit: int) -> tuple[list[dict], int | None]:
    s = [r for r in rows if after_id is None or r['id'] >= after_id][:limit]  # BUG: >= duplicates cursor & wrong next!
    return s, (s[-1]['id'] if s else None)
