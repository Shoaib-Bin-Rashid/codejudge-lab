#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

inline bool is_valid_utf8(const std::vector<uint8_t>& data) {
    std::size_t i = 0;
    while (i < data.size()) {
        uint8_t b = data[i];
        int need = 0;
        if ((b & 0x80) == 0) need = 0;
        else if ((b & 0xE0) == 0xC0) need = 1;
        else if ((b & 0xF0) == 0xE0) need = 2;
        else if ((b & 0xF8) == 0xF0) need = 3;
        else return false;
        if (i + static_cast<std::size_t>(need) >= data.size()) return false;
        for (int k = 1; k <= need; ++k) {
            if ((data[i + static_cast<std::size_t>(k)] & 0xC0) != 0x80) return false;
        }
        i += static_cast<std::size_t>(1 + need);
    }
    return true;
}
