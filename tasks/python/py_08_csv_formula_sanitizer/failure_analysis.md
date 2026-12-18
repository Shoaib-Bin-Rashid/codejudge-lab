# Failure Analysis — py_08_csv_formula_sanitizer

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Checks only `s[0] in ("=", "+", "-", "@")`, leaving leading-whitespace bypasses like `"   =HYPERLINK(...)"`, `"	=1+1"`, and `"
=1+1"` unneutralized — a well-known OWASP CSV injection bypass.
2. Wraps comma-containing cells in quotes without escaping internal `"` to `""`, producing malformed CSV that breaks parsers.

## Failing Benchmark Tests
- `test_leading_whitespace_formula_bypass_neutralized`
- `test_rfc4180_quote_escaping`
- `test_multiline_cell_quoted_and_sanitized`
