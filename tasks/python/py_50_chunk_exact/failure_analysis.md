# Failure Analysis — py_50_chunk_exact

## Defect in `candidates/flawed_subtle.py`
The loop range stops at `len(items) - size + 1`, so only full chunks are produced and a shorter final chunk is lost. `size` is not validated explicitly: 0 still raises `ValueError` (from `range`), but a negative size returns an empty list.

## Exposing Input
- `chunk_list([1, 2, 3, 4, 5], 2)`: reference `[[1, 2], [3, 4], [5]]`, flawed solution `[[1, 2], [3, 4]]`.
- `chunk_list([1, 2], -1)`: reference raises `ValueError`, flawed solution `[]`.

## Failing Benchmark Tests
- `test_trailing`
