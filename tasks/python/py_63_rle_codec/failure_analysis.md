# Failure Analysis — py_63_rle_codec

## Defect in `candidates/flawed_subtle.py`
A run is appended only when the next different character is seen. After the loop the final run is never appended, so every non-empty input loses its last run.

## Exposing Input
- `rle_encode('aab')`: reference `[('a', 2), ('b', 1)]`, flawed solution `[('a', 2)]`.
- `rle_encode('a')`: reference `[('a', 1)]`, flawed solution `[]`.

## Failing Benchmark Tests
- `test_one`
- `test_two`
- `test_runs`
- `test_alt`
- `test_len`
