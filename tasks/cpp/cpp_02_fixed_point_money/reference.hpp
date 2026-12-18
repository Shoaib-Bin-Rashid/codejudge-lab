#pragma once
#include <cstdint>
#include <limits>
#include <stdexcept>

namespace money {

inline int64_t safe_add(int64_t a, int64_t b) {
    if ((b > 0 && a > std::numeric_limits<int64_t>::max() - b) ||
        (b < 0 && a < std::numeric_limits<int64_t>::min() - b)) {
        throw std::overflow_error("int64 add overflow");
    }
    return a + b;
}

inline int64_t safe_mul(int64_t a, int64_t b) {
    __int128 prod = static_cast<__int128>(a) * static_cast<__int128>(b);
    if (prod > std::numeric_limits<int64_t>::max() ||
        prod < std::numeric_limits<int64_t>::min()) {
        throw std::overflow_error("int64 mul overflow");
    }
    return static_cast<int64_t>(prod);
}

inline int64_t div_half_even(int64_t num, int64_t den) {
    if (den == 0) throw std::invalid_argument("division by zero");
    if (num == std::numeric_limits<int64_t>::min() && den == -1) {
        throw std::overflow_error("int64 div overflow");
    }
    bool neg = (num < 0) != (den < 0);
    unsigned __int128 unum = num < 0 ? -static_cast<unsigned __int128>(num) : static_cast<unsigned __int128>(num);
    unsigned __int128 uden = den < 0 ? -static_cast<unsigned __int128>(den) : static_cast<unsigned __int128>(den);
    unsigned __int128 q = unum / uden;
    unsigned __int128 r = unum % uden;
    unsigned __int128 twice_r = r * 2;
    if (twice_r > uden || (twice_r == uden && (q % 2 == 1))) {
        ++q;
    }
    __int128 signed_q = neg ? -static_cast<__int128>(q) : static_cast<__int128>(q);
    return static_cast<int64_t>(signed_q);
}

} // namespace money
