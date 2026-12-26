# Task py_08: OWASP Formula-Hardened RFC 4180 CSV Serializer

## Problem Statement
Financial and security exports opened in Excel/LibreOffice/Google Sheets are vulnerable to CSV
Formula Injection (DDE/spreadsheet command execution) when cells begin with `=`, `+`, `-`, `@`, `\t`, or `\r`.

Implement `serialize_safe_csv(headers: list[str], rows: list[list[object]]) -> str`:
1. Output uses CRLF (`\r\n`) line endings per RFC 4180 (including trailing CRLF when headers are non-empty; empty headers returns `""`).
   The header line comes first, then one line per row, cells joined by `,`. Header cells go through the same
   conversion, formula neutralization and quoting as data cells.
2. Every row length must equal `len(headers)`, else raise `ValueError`.
3. `None` converts to `""`; booleans/numbers/strings convert via `str(val)`.
4. **Whitespace-Hardened Formula Neutralization:**
   - Leading whitespace (` `, `\t`, `\r`, `\n`) can hide formula triggers in spreadsheet importers!
   - If the string value starts with `=`, `+`, `-`, `@`, `\t`, or `\r`, OR if `val.lstrip(" \t\r\n")` starts with `=`, `+`, `-`, or `@`, prefix the **entire cell** with a single apostrophe (`'`).
   - **Numeric Exception:** Pure numeric values (int/float passed as numeric types, e.g. `-42`, `-3.14`, NOT string `"-1+1"`!) MUST NOT be prefixed with `'`. String values like `"-42"` or `"-1+1"` MUST be prefixed with `'`.
5. **RFC 4180 Quoting:** If the (post-neutralized) cell contains `,`, `"`, `\r`, or `\n`, wrap in double quotes and double any internal `"` (`""`). The apostrophe goes inside the quotes (`"'@SUM(1,2)"`).

Input domain: a row whose only cell is empty (`[""]` or `[None]` with a single header) is not exercised and its output is unspecified.

## Example
```python
serialize_safe_csv(["Item", "Amount"], [["Coffee", -450], ["=SUM(A1,A2)", "-450"], [None, "  +1"]])
# 'Item,Amount\r\nCoffee,-450\r\n"\'=SUM(A1,A2)",\'-450\r\n,\'  +1\r\n'

serialize_safe_csv(["=1+1"], [])   # "'=1+1\r\n"
```
