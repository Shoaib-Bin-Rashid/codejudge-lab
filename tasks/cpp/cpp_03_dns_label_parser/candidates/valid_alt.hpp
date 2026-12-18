#pragma once
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

inline std::string parse_dns_name(const std::vector<uint8_t>& pkt, std::size_t offset) {
    if (offset >= pkt.size()) throw std::runtime_error("oob");
    std::unordered_set<std::size_t> seen;
    std::string name;
    std::size_t cur = offset;

    while (cur < pkt.size()) {
        if (!seen.insert(cur).second) throw std::runtime_error("loop detected");
        uint8_t b = pkt[cur];
        if (b == 0) return name;
        if ((b & 0xC0) == 0xC0) {
            if (cur + 1 >= pkt.size()) throw std::runtime_error("short ptr");
            std::size_t dst = ((static_cast<std::size_t>(b & 0x3F)) << 8) | pkt[cur + 1];
            if (dst >= pkt.size()) throw std::runtime_error("bad ptr");
            cur = dst;
        } else if ((b & 0xC0) == 0) {
            std::size_t l = b;
            if (cur + 1 + l > pkt.size()) throw std::runtime_error("short label");
            if (!name.empty()) name += '.';
            for (std::size_t i = 0; i < l; ++i) name.push_back(static_cast<char>(pkt[cur + 1 + i]));
            if (name.size() > 253) throw std::runtime_error("too long");
            cur += 1 + l;
        } else {
            throw std::runtime_error("reserved bits");
        }
    }
    throw std::runtime_error("missing null terminator");
}
