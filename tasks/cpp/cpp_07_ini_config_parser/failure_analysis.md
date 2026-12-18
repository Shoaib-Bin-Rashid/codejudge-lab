# Failure Analysis — cpp_07_ini_config_parser

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Strips inline `#` and `;` comments with `line.find_first_of("#;")` *before* lexing quotes, truncating quoted secrets like `password = "p@ss#word;123"` into `"p@ss` and silently accepting unclosed quotes or trailing garbage.

## Why Naive Tests Miss It
- Standard global keys, sections, and unquoted inline comments pass (`4/8` checks pass).

## Failing Benchmark Checks
- `quoted_hash_and_semicolon_preserved`
- `escaped_quote_handled`
- `unclosed_quote_throws`
- `trailing_garbage_throws`

## Engineering Fix
Lex double-quoted values character-by-character with escape handling until the matching closing `"`, then validate that only whitespace or a `#`/`;` comment follows.
