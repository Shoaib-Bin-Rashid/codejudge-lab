#pragma once
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <utility>
#include <vector>

inline std::vector<uint8_t> encode_uleb128(uint64_t v) {
    std::vector<uint8_t> bytes;
    while (v >= 0x80u) {
        bytes.push_back(static_cast<uint8_t>((v & 0x7Fu) | 0x80u));
        v >>= 7;
    }
    bytes.push_back(static_cast<uint8_t>(v));
    return bytes;
}

inline std::pair<uint64_t, std::size_t> decode_uleb128(const std::vector<uint8_t>& data, std::size_t offset = 0) {
    if (offset >= data.size()) throw std::runtime_error("oob");
    uint64_t acc = 0;
    for (std::size_t i = 0; i < 10; ++i) {
        if (offset + i >= data.size()) throw std::runtime_error("truncated");
        uint8_t b = data[offset + i];
        if (i == 9 && (b & 0xFEu) != 0) throw std::overflow_error("64-bit overflow");
        acc |= static_cast<uint64_t>(b & 0x7Fu) << (i * 7);
        if ((b & 0x80u) == 0) return {acc, i + 1};
    }
    throw std::overflow_error("too many bytes");
}
