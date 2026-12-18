#pragma once
#include <array>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <vector>

inline std::string b64url_encode(const std::vector<uint8_t>& data) {
    static constexpr char kAlpha[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
    std::string out;
    out.reserve(((data.size() + 2) / 3) * 4);
    std::size_t i = 0;
    while (i + 3 <= data.size()) {
        uint32_t v = (static_cast<uint32_t>(data[i]) << 16) | (static_cast<uint32_t>(data[i + 1]) << 8) | data[i + 2];
        out.push_back(kAlpha[(v >> 18) & 0x3F]);
        out.push_back(kAlpha[(v >> 12) & 0x3F]);
        out.push_back(kAlpha[(v >> 6) & 0x3F]);
        out.push_back(kAlpha[v & 0x3F]);
        i += 3;
    }
    std::size_t rem = data.size() - i;
    if (rem == 1) {
        uint32_t v = static_cast<uint32_t>(data[i]) << 16;
        out.push_back(kAlpha[(v >> 18) & 0x3F]);
        out.push_back(kAlpha[(v >> 12) & 0x3F]);
    } else if (rem == 2) {
        uint32_t v = (static_cast<uint32_t>(data[i]) << 16) | (static_cast<uint32_t>(data[i + 1]) << 8);
        out.push_back(kAlpha[(v >> 18) & 0x3F]);
        out.push_back(kAlpha[(v >> 12) & 0x3F]);
        out.push_back(kAlpha[(v >> 6) & 0x3F]);
    }
    return out;
}

inline std::vector<uint8_t> b64url_decode(const std::string& s) {
    if (s.size() % 4 == 1) throw std::invalid_argument("invalid base64url length");
    auto val = [](unsigned char c) -> int {
        if (c >= 'A' && c <= 'Z') return c - 'A';
        if (c >= 'a' && c <= 'z') return 26 + (c - 'a');
        if (c >= '0' && c <= '9') return 52 + (c - '0');
        if (c == '-') return 62;
        if (c == '_') return 63;
        return -1;
    };
    std::vector<uint8_t> out;
    out.reserve((s.size() * 3) / 4);
    std::size_t i = 0;
    while (i + 4 <= s.size()) {
        int a = val(static_cast<unsigned char>(s[i]));
        int b = val(static_cast<unsigned char>(s[i + 1]));
        int c = val(static_cast<unsigned char>(s[i + 2]));
        int d = val(static_cast<unsigned char>(s[i + 3]));
        if (a < 0 || b < 0 || c < 0 || d < 0) throw std::invalid_argument("bad char");
        uint32_t v = (static_cast<uint32_t>(a) << 18) | (static_cast<uint32_t>(b) << 12) |
                     (static_cast<uint32_t>(c) << 6) | static_cast<uint32_t>(d);
        out.push_back(static_cast<uint8_t>((v >> 16) & 0xFF));
        out.push_back(static_cast<uint8_t>((v >> 8) & 0xFF));
        out.push_back(static_cast<uint8_t>(v & 0xFF));
        i += 4;
    }
    std::size_t rem = s.size() - i;
    if (rem == 2) {
        int a = val(static_cast<unsigned char>(s[i]));
        int b = val(static_cast<unsigned char>(s[i + 1]));
        if (a < 0 || b < 0) throw std::invalid_argument("bad char");
        if ((b & 0x0F) != 0) throw std::invalid_argument("non-canonical trailing bits");
        out.push_back(static_cast<uint8_t>((a << 2) | (b >> 4)));
    } else if (rem == 3) {
        int a = val(static_cast<unsigned char>(s[i]));
        int b = val(static_cast<unsigned char>(s[i + 1]));
        int c = val(static_cast<unsigned char>(s[i + 2]));
        if (a < 0 || b < 0 || c < 0) throw std::invalid_argument("bad char");
        if ((c & 0x03) != 0) throw std::invalid_argument("non-canonical trailing bits");
        out.push_back(static_cast<uint8_t>((a << 2) | (b >> 4)));
        out.push_back(static_cast<uint8_t>(((b & 0x0F) << 4) | (c >> 2)));
    }
    return out;
}
