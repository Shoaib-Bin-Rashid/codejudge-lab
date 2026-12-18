# Failure Analysis — cpp_13_varint_leb128_codec

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Shifts the 10th byte left by 63 without validating `byte <= 0x01`, silently truncating bits 64+ (`0x02 << 63 == 0` in `uint64_t`) and throwing `runtime_error` instead of `overflow_error` on 11-byte payloads.

## Why Naive Tests Miss It
- `0`, `624485`, `UINT64_MAX`, empty, and truncated tests all pass (`6/8` checks pass).

## Failing Benchmark Checks
- `tenth_byte_overflow_throws`
- `eleven_byte_overflow_throws`

## Engineering Fix
Validate `if (shift == 63 && byte > 0x01u) throw std::overflow_error(...)` before shifting.
