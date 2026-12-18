#pragma once
#include <cstdint>
#include <limits>
#include <stdexcept>

namespace money {

inline int64_t safe_add(int64_t a, int64_t b) {
    int64_t res = 0;
    if (__builtin_add_overflow(a, b, &res)) throw std::overflow_error("add overflow");
    return res;
}

inline int64_t safe_mul(int64_t a, int64_t b) {
    int64_t res = 0;
    if (__builtin_mul_overflow(a, b, &res)) throw std::overflow_error("mul overflow");
    return res;
}

inline int64_t div_half_even(int64_t num, int64_t den) {
    if (den == 0) throw std::invalid_argument("zero den");
    if (num == std::numeric_limits<int64_t>::min() && den == -1) {
        throw std::overflow_error("overflow");
    }
    int64_t q = num / den;
    int64_t r = num % den;
    if (r == 0) return q;
    unsigned __int128 ar = r < 0 ? -static_cast<unsigned __int128>(r) : static_cast<unsigned __int128>(r);
    unsigned __int128 ad = den < 0 ? -static_cast<unsigned __int128>(den) : static_cast<unsigned __int128>(den);
    bool round_away = (ar * 2 > ad) || (ar * 2 == ad && (q & 1) != 0);
    if (!round_away) return q;
    bool neg = (num < 0) != (den < 0);
    return neg ? (q - 1) : (q + 1);
}

} // namespace money
