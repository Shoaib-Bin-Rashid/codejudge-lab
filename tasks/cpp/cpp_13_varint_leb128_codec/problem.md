# Task cpp_13: Unsigned LEB128 Varint Codec with 64-Bit Overflow Guard (C++17)

## Problem Statement
Implement:
1. `std::vector<uint8_t> encode_uleb128(uint64_t value)`
2. `std::pair<uint64_t, std::size_t> decode_uleb128(const std::vector<uint8_t>& buf, std::size_t offset = 0)`:
   - Returns `{decoded_value, bytes_consumed}`.
   - Throws `std::runtime_error` on empty/truncated stream (EOF while continuation bit `0x80` is still set).
   - **64-Bit Overflow Guard:** A `uint64_t` takes at most **10 bytes**, and the 10th byte (`shift == 63`) may ONLY carry value `0x00` or `0x01` (bit 0 only; values `>= 0x02` overflow 64 bits and MUST throw `std::overflow_error`, NEVER invoke UB `<< 64`!).
