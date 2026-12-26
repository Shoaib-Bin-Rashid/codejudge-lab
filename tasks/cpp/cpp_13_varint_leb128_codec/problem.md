# Task cpp_13: Unsigned LEB128 Varint Codec with 64-Bit Overflow Guard (C++17)

## Problem Statement
Implement (header-only, global namespace; the header must include `<cstdint>` so that `uint8_t`/`uint64_t` are usable unqualified by callers):
1. `std::vector<uint8_t> encode_uleb128(uint64_t value)`: minimal-length unsigned LEB128 (7 value bits per byte, least significant group first, bit `0x80` set on every byte except the last). `0` encodes to the single byte `0x00`; `UINT64_MAX` encodes to exactly 10 bytes.
2. `std::pair<uint64_t, std::size_t> decode_uleb128(const std::vector<uint8_t>& buf, std::size_t offset = 0)`:
   - Decodes one varint starting at `buf[offset]` and returns `{decoded_value, bytes_consumed}` (`bytes_consumed` counts from `offset`).
   - Throws `std::runtime_error` on empty/truncated stream (`offset >= buf.size()`, or EOF while continuation bit `0x80` is still set).
   - **64-Bit Overflow Guard:** A `uint64_t` takes at most **10 bytes**, and the 10th byte (`shift == 63`) may ONLY carry value `0x00` or `0x01` (bit 0 only; values `>= 0x02` overflow 64 bits and MUST throw `std::overflow_error`, NEVER invoke UB `<< 64`!). This includes a 10th byte with the continuation bit set (e.g. `0x81`), i.e. any encoding longer than 10 bytes.

## Examples
- `encode_uleb128(300) == {0xAC, 0x02}`; `encode_uleb128(624485) == {0xE5, 0x8E, 0x26}`.
- `decode_uleb128({0xAC, 0x02}) == {300, 2}`; `decode_uleb128({0x00, 0xAC, 0x02}, 1) == {300, 2}`.
- `decode_uleb128({0x80, 0x80})` throws `std::runtime_error`; nine `0x80` bytes followed by `0x02` throws `std::overflow_error`.
