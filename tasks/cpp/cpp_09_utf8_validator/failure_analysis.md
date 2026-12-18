# Failure Analysis — cpp_09_utf8_validator

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Checks only leading/continuation bit masks (`110xxxxx 10xxxxxx`), accepting overlong encodings (`0xC0 0xAF`), UTF-16 surrogates (`0xED 0xA0 0x80`), and out-of-range codepoints (`> U+10FFFF`).

## Why Naive Tests Miss It
- Empty buffers, ASCII, valid 2/3/4-byte UTF-8, and truncated sequences all pass (`4/8` checks pass).

## Failing Benchmark Checks
- `overlong_slash_rejected`
- `overlong_3byte_rejected`
- `utf16_surrogate_rejected`
- `above_u10ffff_rejected`

## Engineering Fix
Decode the scalar codepoint (or enforce RFC 3629 byte-range tables) and reject `cp < min_cp`, `0xD800 <= cp <= 0xDFFF`, and `cp > 0x10FFFF`.
