# Stable Keyset Pagination Slicer

## Task
Return one page of rows using keyset (cursor) pagination on the integer field `id`. Every row is a dict with a unique `id`; `rows` may be in any order.

Use only the Python standard library and define exactly this interface:

```python
def keyset_page(rows: list[dict], after_id: int | None, limit: int) -> tuple[list[dict], int | None]
```

## Requirements
- Order the rows by `id` ascending.
- If `after_id` is not `None`, keep only rows with `id > after_id` (the cursor row itself is excluded).
- The page is the first `limit` remaining rows.
- Return the tuple `(page, next_cursor)`. `next_cursor` is the `id` of the last row of the page when further rows exist after the page, and `None` when the page reaches the end (including when the page is empty or exactly exhausts the rows).
- `limit <= 0` raises `ValueError`.

## Examples
```python
rows = [{'id': 3}, {'id': 1}, {'id': 2}]
keyset_page(rows, None, 2)  # -> ([{'id': 1}, {'id': 2}], 2)
keyset_page(rows, 2, 2)  # -> ([{'id': 3}], None)
keyset_page(rows, None, 3)  # -> ([{'id': 1}, {'id': 2}, {'id': 3}], None)
keyset_page([], None, 2)  # -> ([], None)
```
