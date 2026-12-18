# Task cpp_07: Quote-Aware Strict INI Configuration Parser (C++17)

## Problem Statement
Implement `std::map<std::string, std::map<std::string, std::string>> parse_ini(const std::string& text)`:
- Supports `[section]` headers (keys before any section go under `""`).
- Ignores blank lines and full-line comments starting with `#` or `;`.
- Trims whitespace around section names, keys, and unquoted values.
- **Quoted Values (`"..."`):** Preserves inner whitespace AND inner `#`/`;` characters (e.g., `secret = "a#b;c"` -> `a#b;c`), supports `\"` and `\\` escapes, and strips trailing inline `#`/`;` comments AFTER the closing quote!
- **Validation (throw `std::runtime_error`):** unclosed `[section`, unclosed `"quote`, line missing `=`, empty key, or garbage text after closing quote (other than whitespace or `#`/`;` comment).
