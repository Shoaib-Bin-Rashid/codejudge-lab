# Task cpp_03: RFC 1035 DNS Wire-Format Name Parser with Loop Guard (C++17)

## Problem Statement
Implement `std::string parse_dns_name(const std::vector<uint8_t>& packet, std::size_t offset)` (header-only, global namespace; the header must include `<cstdint>` so that `uint8_t` is usable unqualified by callers):
- Parses a DNS QNAME starting at `offset` in `packet` and returns the labels joined by `'.'` with label bytes copied unchanged (no case conversion, no trailing dot), e.g. `"api.example.com"`, or `""` when the name is just the root byte `0x00`. A label is a length byte `1..63` followed by that many bytes; the name ends at the first `0x00` length byte.
- Supports RFC 1035 compression pointers (`(byte & 0xC0) == 0xC0`, 14-bit target offset `((b0 & 0x3F) << 8) | b1`, measured from the start of `packet`); parsing continues at the target and the name ends at the terminator reached there.
- **Security & Robustness Checks (throw `std::runtime_error` on violation):**
  1. Out-of-bounds offset (`offset >= packet.size()`), pointer target outside the packet, truncated label/pointer, or reaching the end of the packet without a terminating `0x00` byte.
  2. Reserved label header bits (`(b & 0xC0) == 0x40` or `0x80`).
  3. **Compression Pointer Loops** (e.g., pointer targeting itself or a cycle `A -> B -> A` MUST throw, NEVER hang!).
  4. Total length of the returned dotted string exceeding 253 characters (exactly 253 is accepted).

## Examples
- `{3,'w','w','w', 0}`, offset `0` -> `"www"`; offset `4` -> `""`.
- `{1,'a', 0, 1,'b', 0xC0, 0x00}`, offset `3` -> `"b.a"` (label `b`, then a pointer to offset 0).
- `{3,'a','b','c'}`, offset `0` -> throws `std::runtime_error` (no terminator).
