# Failure Analysis — py_67_canonical_query_str

## Defect in `candidates/flawed_subtle.py`
Pairs are joined in dict insertion order and nothing is percent-encoded. Two equal parameter sets can produce different strings, and a value containing `&` or a space changes the structure of the query.

## Exposing Input
- `canonical_query({'z': '1', 'a': '2'})`: reference `'a=2&z=1'`, flawed solution `'z=1&a=2'`.
- `canonical_query({'q': 'a b&c'})`: reference `'q=a%20b%26c'`, flawed solution `'q=a b&c'`.

## Failing Benchmark Tests
- `test_sorted`
- `test_escaped`
