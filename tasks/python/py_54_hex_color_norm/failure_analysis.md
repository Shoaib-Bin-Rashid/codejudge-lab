# Failure Analysis — py_54_hex_color_norm

## Defect in `candidates/flawed_subtle.py`
The function only strips and lower-cases its input. Three-digit shorthand is not expanded and nothing is validated, so malformed colours are returned as if they were valid.

## Exposing Input
- `norm_hex_color('#F0A')`: reference `'#ff00aa'`, flawed solution `'#f0a'`.
- `norm_hex_color('#12345')`: reference raises `ValueError`, flawed solution `'#12345'`.

## Failing Benchmark Tests
- `test_expand_3`
- `test_invalid`
