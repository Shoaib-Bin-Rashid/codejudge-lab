# Half-Open Interval Merger

## Task
Merge half-open integer intervals `[start, end)` given in any order.

Use only the Python standard library and define exactly this interface:

```python
def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]
```

## Requirements
- If any interval has `start > end`, raise `ValueError`.
- Empty intervals (`start == end`) are dropped.
- Two intervals are merged when they overlap or touch, that is when the next `start` is `<=` the current `end` (`(1, 3)` and `(3, 5)` become `(1, 5)`).
- Return the merged intervals as a list of `(start, end)` tuples sorted by `start`. An empty input returns `[]`.

## Examples
```python
merge_intervals([(1, 4), (2, 5)])  # -> [(1, 5)]
merge_intervals([(1, 3), (3, 5)])  # -> [(1, 5)]
merge_intervals([(5, 6), (2, 2), (1, 2)])  # -> [(1, 2), (5, 6)]
merge_intervals([(5, 1)])  # raises ValueError
```
