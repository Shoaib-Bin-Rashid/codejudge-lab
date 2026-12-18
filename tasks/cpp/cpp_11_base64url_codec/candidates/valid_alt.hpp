#pragma once
#include <array>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <vector>

inline std::string b64url_encode(const std::vector<uint8_t>& bytes) {
    static const std::string tbl = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
    std::string res;
    uint32_t acc = 0;
    int bits = 0;
    for (uint8_t byte : bytes) {
        acc = (acc << 8) | byte;
        bits += 8;
        while (bits >= 6) {
            bits -= 6;
            res.push_back(tbl[(acc >> bits) & 0x3F]);
        }
    }
    if (bits > 0) {
        res.push_back(tbl[(acc << (6 - bits)) & 0x3F]);
    }
    return res;
}

inline std::vector<uint8_t> b64url_decode(const std::string& input) {
    if (input.size() % 4 == 1) throw std::invalid_argument("bad len");
    std::array<int, 256> lut;
    lut.fill(-1);
    const std::string tbl = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
    for (int i = 0; i < 64; ++i) lut[static_cast<unsigned char>(tbl[i])] = i;

    std::vector<uint8_t> out;
    uint32_t acc = 0;
    int bits = 0;
    for (unsigned char ch : input) {
        int v = lut[ch];
        if (v < 0) throw std::invalid_argument("bad alphabet");
        acc = (acc << 6) | static_cast<uint32_t>(v);
        bits += 6;
        if (bits >= 8) {
            bits -= 8;
            out.push_back(static_cast<uint8_t>((acc >> bits) & 0xFF));
        }
    }
    if (bits > 0 && (acc & ((1u << bits) - 1u)) != 0) {
        throw std::invalid_argument("non-zero pad bits");
    }
    return out;
}
