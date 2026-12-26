# Failure Analysis — py_37_sql_like_escape

## Defect in `candidates/flawed_subtle.py`
`%` and `_` are escaped but the escape character itself is not, so a backslash in the input combines with the following character and changes the meaning of the pattern. The length of `esc` is not validated.

## Exposing Input
- `escape_like('a\\b')`: reference `'a\\\\b'`, flawed solution `'a\\b'`.
- `escape_like('x', 'ab')`: reference raises `ValueError`, flawed solution `'x'`.

## Failing Benchmark Tests
- `test_escape_char_itself`
- `test_bad_esc`
