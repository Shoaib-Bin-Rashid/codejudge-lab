# Failure Analysis — py_56_csv_row_dict

## Defect in `candidates/flawed_subtle.py`
`dict(zip(headers, values))` stops at the shorter list and lets a repeated header overwrite the earlier value, so extra columns and duplicate headers lose data without any error.

## Exposing Input
- `zip_row(['a'], ['1', '2'])`: reference raises `ValueError`, flawed solution `{'a': '1'}`.
- `zip_row(['a', 'a'], ['1', '2'])`: reference raises `ValueError`, flawed solution `{'a': '2'}`.

## Failing Benchmark Tests
- `test_len_mismatch`
- `test_dup_header`
