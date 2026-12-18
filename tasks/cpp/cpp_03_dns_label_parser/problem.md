# Task cpp_03: RFC 1035 DNS Wire-Format Name Parser with Loop Guard (C++17)

## Problem Statement
Implement `std::string parse_dns_name(const std::vector<uint8_t>& packet, std::size_t offset)`:
- Parses a DNS QNAME starting at `offset` in `packet` and returns dot-separated lowercase-preserved labels (e.g., `"api.example.com"`, or `""` for root `0x00`).
- Supports RFC 1035 compression pointers (`(byte & 0xC0) == 0xC0`, 14-bit target offset `((b0 & 0x3F) << 8) | b1`).
- **Security & Robustness Checks (throw `std::runtime_error` on violation):**
  1. Out-of-bounds offset or truncated label/pointer.
  2. Reserved label header bits (`(b & 0xC0) == 0x40` or `0x80`).
  3. **Compression Pointer Loops** (e.g., pointer targeting itself or a cycle `A -> B -> A` MUST throw, NEVER hang!).
  4. Total domain name length exceeding 253 characters.
