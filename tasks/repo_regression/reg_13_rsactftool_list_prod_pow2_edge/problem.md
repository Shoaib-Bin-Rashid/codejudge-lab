# Regression Task 13: Iterative `list_prod` & Non-Positive `is_pow2` Guard

Reproduced from `RsaCtfTool/RsaCtfTool` (`b0b176f`, MIT). In `numlib/ops.py`:
1. `list_prod(xs)` uses recursion with slice copying (`xs[0] * list_prod(xs[1:])`), hitting
   `RecursionError` on lists >1000 elements.
2. `is_pow2(n)` checks `(n & (n - 1)) == 0` without enforcing `n > 0`, wrongly returning `True` for `0`.
Fix both functions while keeping `numlib/parity.py` green.
