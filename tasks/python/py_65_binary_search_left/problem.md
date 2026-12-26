# First-Occurrence Binary Search

## Task
Find the insertion point of `target` in a list sorted in ascending order (duplicates allowed).

Use only the Python standard library and define exactly this interface:

```python
def lower_bound(arr: list[int], target: int) -> int
```

## Requirements
- Return the smallest index `i` such that `arr[i] >= target`.
- If `target` occurs several times, this is the index of its first occurrence.
- If every element is smaller than `target`, return `len(arr)`; an empty list returns 0.

## Examples
```python
lower_bound([1, 2, 2, 2, 3], 2)  # -> 1
lower_bound([1, 3, 5], 4)  # -> 2
lower_bound([1, 3, 5], 9)  # -> 3
lower_bound([], 5)  # -> 0
```
