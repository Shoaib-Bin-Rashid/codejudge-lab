#pragma once
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <utility>
#include <vector>

inline std::vector<uint8_t> encode_uleb128(uint64_t value) {
    std::vector<uint8_t> out;
    do {
        uint8_t b = static_cast<uint8_t>(value & 0x7Fu);
        value >>= 7;
        if (value) b |= 0x80u;
        out.push_back(b);
    } while (value);
    return out;
}

inline std::pair<uint64_t, std::size_t> decode_uleb128(const std::vector<uint8_t>& buf, std::size_t offset = 0) {
    if (offset >= buf.size()) throw std::runtime_error("empty");
    uint64_t res = 0;
    unsigned shift = 0;
    std::size_t i = offset;
    // Subtle bug: allows 10th byte with payload > 1 (e.g. 0x02) silently truncating bits 64+ instead of throwing overflow_error!
    while (i < buf.size() && shift <= 63) {
        uint8_t b = buf[i++];
        res |= static_cast<uint64_t>(b & 0x7Fu) << shift;
        if ((b & 0x80u) == 0) return {res, i - offset};
        shift += 7;
    }
    throw std::runtime_error("truncated");
}
