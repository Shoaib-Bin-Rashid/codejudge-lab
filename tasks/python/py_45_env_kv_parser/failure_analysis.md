# Failure Analysis — py_45_env_kv_parser

## Defect in `candidates/flawed_subtle.py`
Lines are split without stripping, quotes are left in the value, and lines without `=` are filtered out instead of raising, so a malformed file is accepted and quoted values keep their quote characters.

## Exposing Input
- `parse_env('K="hello world"')`: reference `{'K': 'hello world'}`, flawed solution `{'K': '"hello world"'}`.
- `parse_env('BROKEN_LINE')`: reference raises `ValueError`, flawed solution `{}`.

## Failing Benchmark Tests
- `test_quoted`
- `test_bad_line_raises`
