# Failure Analysis — py_58_balanced_brackets

## Defect in `candidates/flawed_subtle.py`
The function only compares how many opening and closing brackets of each kind occur. Order and nesting are ignored, so `)(` and `([)]` are reported as balanced.

## Exposing Input
- `is_balanced(')(')`: reference `False`, flawed solution `True`.
- `is_balanced('([)]')`: reference `False`, flawed solution `True`.

## Failing Benchmark Tests
- `test_wrong_order`
- `test_interleaved`
