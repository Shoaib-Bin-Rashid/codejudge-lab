#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

inline bool is_valid_utf8(const std::vector<uint8_t>& buf) {
    std::size_t idx = 0;
    while (idx < buf.size()) {
        uint8_t lead = buf[idx];
        uint32_t cp = 0;
        std::size_t extra = 0;
        uint32_t min_cp = 0;
        if ((lead & 0x80) == 0x00) {
            ++idx;
            continue;
        } else if ((lead & 0xE0) == 0xC0) {
            cp = lead & 0x1F;
            extra = 1;
            min_cp = 0x80;
        } else if ((lead & 0xF0) == 0xE0) {
            cp = lead & 0x0F;
            extra = 2;
            min_cp = 0x800;
        } else if ((lead & 0xF8) == 0xF0) {
            cp = lead & 0x07;
            extra = 3;
            min_cp = 0x10000;
        } else {
            return false;
        }
        if (idx + extra >= buf.size()) return false;
        for (std::size_t k = 1; k <= extra; ++k) {
            uint8_t c = buf[idx + k];
            if ((c & 0xC0) != 0x80) return false;
            cp = (cp << 6) | (c & 0x3F);
        }
        if (cp < min_cp || cp > 0x10FFFF || (cp >= 0xD800 && cp <= 0xDFFF)) return false;
        idx += 1 + extra;
    }
    return true;
}
