# Task py_08: OWASP Formula-Hardened RFC 4180 CSV Serializer

## Problem Statement
Financial and security exports opened in Excel/LibreOffice/Google Sheets are vulnerable to CSV
Formula Injection (DDE/spreadsheet command execution) when cells begin with `=`, `+`, `-`, `@`, `	`, or ``.

Implement `serialize_safe_csv(headers: list[str], rows: list[list[object]]) -> str`:
1. Output uses CRLF (`\r\n`) line endings per RFC 4180 (including trailing CRLF when headers are non-empty; empty headers returns `""`).
2. Every row length must equal `len(headers)`, else raise `ValueError`.
3. `None` converts to `""`; booleans/numbers/strings convert via `str(val)`.
4. **Whitespace-Hardened Formula Neutralization:**
   - Leading whitespace (` `, `	`, ``, `
`) can hide formula triggers in spreadsheet importers!
   - If the string value starts with `=`, `+`, `-`, `@`, `	`, or ``, OR if `val.lstrip(" \t\r\n")` starts with `=`, `+`, `-`, or `@`, prefix the **entire cell** with a single apostrophe (`'`).
   - **Numeric Exception:** Pure numeric values (int/float passed as numeric types, e.g. `-42`, `-3.14`, NOT string `"-1+1"`!) MUST NOT be prefixed with `'`. String values like `"-42"` or `"-1+1"` MUST be prefixed with `'`.
5. **RFC 4180 Quoting:** If the (post-neutralized) cell contains `,`, `"`, `\r`, or `\n`, wrap in double quotes and double any internal `"` (`""`).
