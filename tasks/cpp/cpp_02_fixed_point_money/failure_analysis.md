# Failure Analysis — cpp_02_fixed_point_money

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
1. Checks post-overflow wrap-around in `safe_add`, which is undefined behavior in C++ and may be optimized away under `-O2`.
2. Misses `INT64_MIN * -1` in `safe_mul`.
3. Implements `div_half_even` via `std::llround(double(num) / double(den))`, using round-half-away-from-zero (`5/2 -> 3` instead of `2`) and truncating integers above `2^53`.

## Why Naive Tests Miss It
- Basic additions, small multiplications, and non-tie divisions pass (`8/13` checks pass).

## Failing Benchmark Tests
- `mul_int64_min_neg1`
- `half_to_even_2_5`
- `half_to_even_neg_2_5`
- `exact_64bit_no_double_loss`
- `div_min_neg1`

The list above is from the committed run (Apple clang, `-O2`). The overflow check in `add` relies on signed overflow, which is undefined behaviour, so its outcome depends on the compiler: with g++ on Linux (the CI runner) `add_pos_overflow` fails as well.

## Engineering Fix
Use pre-condition bounds or `__int128` / `__builtin_*_overflow` intrinsics, and compute exact quotient + remainder in unsigned 128-bit integer arithmetic with explicit `2 * r == den && (q % 2 == 1)` tie logic.
