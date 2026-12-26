# Failure Analysis — py_65_binary_search_left

## Defect in `candidates/flawed_subtle.py`
The search returns as soon as `arr[mid] == target`. With duplicates that is whichever occurrence the midpoint happens to hit, not the first one.

## Exposing Input
- `lower_bound([1, 2, 2, 2, 3], 2)`: reference `1`, flawed solution `2`.

## Failing Benchmark Tests
- `test_leftmost_dup`
