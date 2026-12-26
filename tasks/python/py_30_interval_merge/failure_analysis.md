# Failure Analysis — py_30_interval_merge

## Defect in `candidates/flawed_subtle.py`
A new interval is opened when `s >= previous end`, so touching intervals such as `(1, 3)` and `(3, 5)` stay separate. Inverted intervals are not rejected and empty intervals are kept in the output.

## Exposing Input
- `merge_intervals([(1, 3), (3, 5)])`: reference `[(1, 5)]`, flawed solution `[(1, 3), (3, 5)]`.
- `merge_intervals([(5, 1)])`: reference raises `ValueError`, flawed solution `[(5, 1)]`.

## Failing Benchmark Tests
- `test_adjacent`
- `test_inverted_rejected`
