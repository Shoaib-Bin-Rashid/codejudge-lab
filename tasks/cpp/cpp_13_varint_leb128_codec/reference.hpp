#pragma once
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <utility>
#include <vector>

inline std::vector<uint8_t> encode_uleb128(uint64_t value) {
    std::vector<uint8_t> out;
    do {
        uint8_t byte = static_cast<uint8_t>(value & 0x7Fu);
        value >>= 7;
        if (value != 0) byte |= 0x80u;
        out.push_back(byte);
    } while (value != 0);
    return out;
}

inline std::pair<uint64_t, std::size_t> decode_uleb128(const std::vector<uint8_t>& buf, std::size_t offset = 0) {
    if (offset >= buf.size()) throw std::runtime_error("empty varint buffer");
    uint64_t result = 0;
    unsigned shift = 0;
    std::size_t pos = offset;

    while (pos < buf.size()) {
        uint8_t byte = buf[pos++];
        if (shift == 63) {
            if (byte > 0x01u) throw std::overflow_error("uleb128 overflows uint64");
        } else if (shift > 63) {
            throw std::overflow_error("uleb128 exceeds 10 bytes");
        }
        result |= static_cast<uint64_t>(byte & 0x7Fu) << shift;
        if ((byte & 0x80u) == 0) {
            return {result, pos - offset};
        }
        shift += 7;
    }
    throw std::runtime_error("truncated uleb128");
}
