#pragma once
#include <cmath>
#include <cstdint>
#include <limits>
#include <stdexcept>

namespace money {

inline int64_t safe_add(int64_t a, int64_t b) {
    // Subtle bug 1: checks post-overflow wrap-around (signed overflow is UB in C++ and breaks under -O2!)
    int64_t s = a + b;
    if ((a > 0 && b > 0 && s < 0) || (a < 0 && b < 0 && s > 0)) {
        throw std::overflow_error("overflow");
    }
    return s;
}

inline int64_t safe_mul(int64_t a, int64_t b) {
    if (a == 0 || b == 0) return 0;
    // Subtle bug 2: misses INT64_MIN * -1 overflow!
    if (a > 0 && b > 0 && a > std::numeric_limits<int64_t>::max() / b) {
        throw std::overflow_error("overflow");
    }
    return a * b;
}

inline int64_t div_half_even(int64_t num, int64_t den) {
    if (den == 0) throw std::invalid_argument("zero");
    // Subtle bug 3: uses double + std::llround (round-half-away-from-zero instead of half-to-even, AND loses 53-bit precision!)
    return static_cast<int64_t>(std::llround(static_cast<double>(num) / static_cast<double>(den)));
}

} // namespace money
