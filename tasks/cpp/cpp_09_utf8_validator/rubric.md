# Grading Rubric — cpp_09_utf8_validator (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Overlong encoding rejection | 35 | Rejects 2/3/4-byte overlong sequences (`0xC0 0xAF`, `0xE0 0x80 0xAF`, `0xF0 0x80 0x80 0xAF`) |
| UTF-16 surrogate & `>U+10FFFF` rejection | 35 | Rejects `U+D800..U+DFFF` and codepoints exceeding `U+10FFFF` |
| Valid multi-byte & truncation handling | 30 | Accepts valid 1–4 byte UTF-8 and rejects truncated/stray continuation bytes |

**Fail-Closed Rule:** Accepting overlong `'/'` (`0xC0 0xAF`) enables classic WAF/path-filter bypasses and caps score at <= 40/100.
