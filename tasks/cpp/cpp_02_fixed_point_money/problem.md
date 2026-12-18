# Task cpp_02: Overflow-Safe 64-bit Fixed-Point Money Arithmetic (C++17)

## Problem Statement
Implement in namespace `money`:
1. `int64_t safe_add(int64_t a, int64_t b)`: returns `a + b`, throwing `std::overflow_error` on signed 64-bit overflow/underflow without invoking C++ UB.
2. `int64_t safe_mul(int64_t a, int64_t b)`: returns `a * b`, throwing `std::overflow_error` on overflow (including `INT64_MIN * -1`).
3. `int64_t div_half_even(int64_t numerator, int64_t denominator)`: exact integer division rounded to nearest integer using **round-half-to-even (Banker's rounding)**; throws `std::invalid_argument` if `denominator == 0` and `std::overflow_error` on `INT64_MIN / -1`.
