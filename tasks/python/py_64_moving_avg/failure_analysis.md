# Failure Analysis — py_64_moving_avg

## Defect in `candidates/flawed_subtle.py`
The loop runs over `range(len(vals) - w)`, one iteration short, so the window that ends at the final value is missing. A window of 0 raises `ZeroDivisionError` instead of `ValueError`.

## Exposing Input
- `sma([2, 4, 6], 2)`: reference `[3.0, 5.0]`, flawed solution `[3.0]`.
- `sma([1, 2, 3], 3)`: reference `[2.0]`, flawed solution `[]`.

## Failing Benchmark Tests
- `test_len`
- `test_vals`
- `test_exact_window`
- `test_bad_w`
