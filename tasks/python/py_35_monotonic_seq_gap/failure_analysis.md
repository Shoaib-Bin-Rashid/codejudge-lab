# Failure Analysis — py_35_monotonic_seq_gap

## Defect in `candidates/flawed_subtle.py`
Only neighbouring list elements are compared and only `seq[i] + 1` is reported, so a gap of more than one number yields just its first value, unsorted input gives wrong results, and negative values are not rejected.

## Exposing Input
- `find_gaps([10, 13])`: reference `[11, 12]`, flawed solution `[11]`.
- `find_gaps([5, 2, 3])`: reference `[4]`, flawed solution `[]`.

## Failing Benchmark Tests
- `test_multi_gap`
- `test_unsorted_and_neg`
