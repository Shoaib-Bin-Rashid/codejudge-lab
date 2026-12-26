# Task cpp_02: Overflow-Safe 64-bit Fixed-Point Money Arithmetic (C++17)

## Problem Statement
Implement in namespace `money` (header-only):
1. `int64_t safe_add(int64_t a, int64_t b)`: returns `a + b`, throwing `std::overflow_error` on signed 64-bit overflow/underflow without invoking C++ UB.
2. `int64_t safe_mul(int64_t a, int64_t b)`: returns `a * b`, throwing `std::overflow_error` on overflow (including `INT64_MIN * -1`).
3. `int64_t div_half_even(int64_t numerator, int64_t denominator)`: exact integer division rounded to nearest integer using **round-half-to-even (Banker's rounding)**; throws `std::invalid_argument` if `denominator == 0` and `std::overflow_error` on `INT64_MIN / -1`.

Rounding rule for `div_half_even`: the mathematically exact quotient `numerator / denominator` is rounded to the nearest integer; only when it lies exactly halfway between two integers is the even one chosen. This applies to negative quotients and negative denominators as well. All results must be exact over the full `int64_t` range (no loss of precision through floating point).

## Examples
- `div_half_even(1, 2) == 0`, `div_half_even(3, 2) == 2`, `div_half_even(-3, 2) == -2`, `div_half_even(5, -2) == -2`.
- `div_half_even(7, 3) == 2`, `div_half_even(8, 3) == 3`, `div_half_even(-8, 3) == -3`.
- `safe_add(INT64_MAX, 1)`, `safe_add(INT64_MIN, -1)` and `safe_mul(INT64_MAX, 2)` throw `std::overflow_error`.
