# Task cpp_09: Strict RFC 3629 UTF-8 Byte Sequence Validator (C++17)

## Problem Statement
Implement `bool is_valid_utf8(const std::vector<uint8_t>& data)`:
Must strictly enforce RFC 3629:
1. Valid 1..4-byte sequences with exact continuation byte pattern `10xxxxxx` (`0x80..0xBF`).
2. Reject **overlong encodings** (e.g., `0xC0 0xAF` for `'/'`, `0xE0 0x80 0xAF`, `0xF0 0x80 0x80 0xAF`).
3. Reject **UTF-16 surrogate codepoints** (`U+D800`..`U+DFFF`, i.e., `0xED 0xA0..0xBF 0x80..0xBF`).
4. Reject codepoints above `U+10FFFF` (`0xF4 0x90..`, `0xF5..0xFF`).
5. Reject truncated trailing sequences.
