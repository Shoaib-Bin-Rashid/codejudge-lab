#pragma once
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <vector>

inline std::string parse_dns_name(const std::vector<uint8_t>& packet, std::size_t offset) {
    if (offset >= packet.size()) throw std::runtime_error("offset out of bounds");
    std::string out;
    std::vector<bool> visited(packet.size(), false);
    std::size_t pos = offset;
    std::size_t hops = 0;

    while (true) {
        if (pos >= packet.size()) throw std::runtime_error("truncated dns name");
        if (visited[pos]) throw std::runtime_error("compression pointer loop");
        visited[pos] = true;

        uint8_t len = packet[pos];
        if (len == 0) break;

        uint8_t tag = len & 0xC0;
        if (tag == 0xC0) {
            if (pos + 1 >= packet.size()) throw std::runtime_error("truncated pointer");
            std::size_t target = (static_cast<std::size_t>(len & 0x3F) << 8) | packet[pos + 1];
            if (target >= packet.size()) throw std::runtime_error("pointer target out of bounds");
            if (++hops > packet.size()) throw std::runtime_error("too many pointer hops");
            pos = target;
            continue;
        }
        if (tag != 0x00) {
            throw std::runtime_error("invalid label header bits");
        }
        if (pos + 1 + len > packet.size()) throw std::runtime_error("truncated label");
        if (!out.empty()) out.push_back('.');
        out.append(reinterpret_cast<const char*>(packet.data() + pos + 1), len);
        if (out.size() > 253) throw std::runtime_error("name exceeds 253 chars");
        pos += 1 + len;
    }
    return out;
}
