# Task cpp_07: Quote-Aware Strict INI Configuration Parser (C++17)

## Problem Statement
Implement `std::map<std::string, std::map<std::string, std::string>> parse_ini(const std::string& text)` (header-only, global namespace), returning `result[section][key] = value`:
- Input is split into lines on `'\n'`; each line is one of: blank, comment, `[section]` header, or `key = value` (split at the first `=`).
- Supports `[section]` headers (keys before any section go under `""`).
- Ignores blank lines and full-line comments starting with `#` or `;`.
- Trims whitespace around section names, keys, and unquoted values.
- **Unquoted Values:** the value ends at the first `#` or `;` (inline comment), and the remainder is trimmed (e.g., `host = localhost # note` -> `localhost`).
- A value is quoted when its first non-whitespace character after `=` is `"`.
- **Quoted Values (`"..."`):** Preserves inner whitespace AND inner `#`/`;` characters (e.g., `secret = "a#b;c"` -> `a#b;c`), supports `\"` and `\\` escapes, and strips trailing inline `#`/`;` comments AFTER the closing quote!
- **Validation (throw `std::runtime_error`):** unclosed `[section`, unclosed `"quote`, line missing `=`, empty key, or garbage text after closing quote (other than whitespace or `#`/`;` comment).

## Example
`parse_ini("top = 1\n[a]\nx = 5 ; note\ny = \" p#q \" # note\n")` (C++ escapes shown) returns `{"": {"top": "1"}, "a": {"x": "5", "y": " p#q "}}`. `parse_ini("a = \"ok\" junk")` throws `std::runtime_error`.
