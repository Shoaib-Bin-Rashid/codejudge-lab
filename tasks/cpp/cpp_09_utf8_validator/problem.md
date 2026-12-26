# Task cpp_09: Strict RFC 3629 UTF-8 Byte Sequence Validator (C++17)

## Problem Statement
Implement `bool is_valid_utf8(const std::vector<uint8_t>& data)` (header-only, global namespace), returning `true` iff the whole byte sequence is well-formed UTF-8 (the empty sequence is valid; the function never throws):
Must strictly enforce RFC 3629:
1. Valid 1..4-byte sequences with exact continuation byte pattern `10xxxxxx` (`0x80..0xBF`).
2. Reject **overlong encodings** (e.g., `0xC0 0xAF` for `'/'`, `0xE0 0x80 0xAF`, `0xF0 0x80 0x80 0xAF`).
3. Reject **UTF-16 surrogate codepoints** (`U+D800`..`U+DFFF`, i.e., `0xED 0xA0..0xBF 0x80..0xBF`).
4. Reject codepoints above `U+10FFFF` (`0xF4 0x90..`, `0xF5..0xFF`).
5. Reject truncated trailing sequences, stray continuation bytes (`0x80..0xBF` where a lead byte is expected), and lead bytes `0xC0`, `0xC1`.

## Examples
- `{}` -> `true`; `{0x48, 0x69}` -> `true`; `{0xC3, 0xA9}` (U+00E9) -> `true`; `{0xF0, 0x9F, 0x98, 0x80}` (U+1F600) -> `true`.
- `{0xE2, 0x82}` -> `false` (truncated); `{0xC0, 0xAF}` -> `false` (overlong); `{0xED, 0xA0, 0x80}` -> `false` (surrogate); `{0xF4, 0x90, 0x80, 0x80}` -> `false` (above U+10FFFF).
