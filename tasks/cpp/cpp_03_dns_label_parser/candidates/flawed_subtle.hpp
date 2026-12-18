#pragma once
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <vector>

inline std::string parse_dns_name(const std::vector<uint8_t>& packet, std::size_t offset) {
    if (offset >= packet.size()) throw std::runtime_error("oob");
    std::string out;
    std::size_t pos = offset;
    // Subtle bugs:
    // 1. Caps iterations at 10000 and silently returns partial name instead of throwing on pointer loop!
    // 2. Does not check reserved bits (0x40/0x80) or 253-char limit!
    for (int steps = 0; steps < 1000 && pos < packet.size(); ++steps) {
        uint8_t len = packet[pos];
        if (len == 0) return out;
        if ((len & 0xC0) == 0xC0) {
            if (pos + 1 >= packet.size()) throw std::runtime_error("trunc");
            pos = ((static_cast<std::size_t>(len & 0x3F)) << 8) | packet[pos + 1];
            continue;
        }
        if (pos + 1 + len > packet.size()) throw std::runtime_error("trunc label");
        if (!out.empty()) out.push_back('.');
        out.append(reinterpret_cast<const char*>(packet.data() + pos + 1), len);
        pos += 1 + len;
    }
    return out; // silently succeeds on loop or missing terminator!
}
