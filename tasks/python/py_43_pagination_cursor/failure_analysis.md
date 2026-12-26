# Failure Analysis — py_43_pagination_cursor

## Defect in `candidates/flawed_subtle.py`
Rows are not sorted, the filter uses `id >= after_id` so the cursor row is returned again on the next page, and the next cursor is always the last id of the page, even on the final page, so a client never sees the end of the listing.

## Exposing Input
```python
rows = [{'id': 3}, {'id': 1}, {'id': 2}]
keyset_page(rows, 1, 2)
```
- Last line: reference `([{'id': 2}, {'id': 3}], None)`, flawed solution `([{'id': 3}, {'id': 1}], 1)`.
```python
rows = [{'id': 3}, {'id': 1}, {'id': 2}]
keyset_page(rows, None, 3)[1]
```
- Last line: reference `None`, flawed solution `2`.

## Failing Benchmark Tests
- `test_first`
- `test_all`
- `test_sorted`
- `test_after_id_exclusive`
- `test_exact_end_no_cursor`
