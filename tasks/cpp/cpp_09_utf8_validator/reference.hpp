#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

inline bool is_valid_utf8(const std::vector<uint8_t>& data) {
    std::size_t i = 0;
    const std::size_t n = data.size();
    while (i < n) {
        uint8_t b0 = data[i];
        if (b0 <= 0x7F) {
            ++i;
            continue;
        }
        if (b0 >= 0xC2 && b0 <= 0xDF) {
            if (i + 1 >= n || (data[i + 1] & 0xC0) != 0x80) return false;
            i += 2;
        } else if (b0 >= 0xE0 && b0 <= 0xEF) {
            if (i + 2 >= n) return false;
            uint8_t b1 = data[i + 1], b2 = data[i + 2];
            if ((b1 & 0xC0) != 0x80 || (b2 & 0xC0) != 0x80) return false;
            if (b0 == 0xE0 && b1 < 0xA0) return false;       // overlong
            if (b0 == 0xED && b1 >= 0xA0) return false;      // surrogate U+D800..U+DFFF
            i += 3;
        } else if (b0 >= 0xF0 && b0 <= 0xF4) {
            if (i + 3 >= n) return false;
            uint8_t b1 = data[i + 1], b2 = data[i + 2], b3 = data[i + 3];
            if ((b1 & 0xC0) != 0x80 || (b2 & 0xC0) != 0x80 || (b3 & 0xC0) != 0x80) return false;
            if (b0 == 0xF0 && b1 < 0x90) return false;       // overlong
            if (b0 == 0xF4 && b1 > 0x8F) return false;       // > U+10FFFF
            i += 4;
        } else {
            return false;
        }
    }
    return true;
}
