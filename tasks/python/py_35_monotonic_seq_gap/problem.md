# Detect Missing Sequence IDs in Stream

## Task
Given sequence numbers received from a stream, report the numbers that are missing.

Use only the Python standard library and define exactly this interface:

```python
def find_gaps(seq: list[int]) -> list[int]
```

## Requirements
- `seq` may be in any order and may contain duplicates.
- Return, in ascending order, every integer strictly between the smallest and the largest value of `seq` that does not occur in `seq`. A gap of several numbers lists each of them (`[10, 13]` gives `[11, 12]`).
- An empty input returns `[]`.
- If `seq` contains a negative number, raise `ValueError`.

## Examples
```python
find_gaps([1, 3, 4])  # -> [2]
find_gaps([10, 13])  # -> [11, 12]
find_gaps([5, 2, 3])  # -> [4]
find_gaps([1, 1, 2])  # -> []
find_gaps([-1, 1])  # raises ValueError
```
