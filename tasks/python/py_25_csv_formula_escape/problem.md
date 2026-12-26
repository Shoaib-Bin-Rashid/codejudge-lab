# Neutralize Spreadsheet Formula Injection in CSV Cells

## Task
Convert a value to the text of one CSV cell and neutralise values that a spreadsheet would run as a formula.

Use only the Python standard library and define exactly this interface:

```python
def sanitize_csv_cell(val: object) -> str
```

## Requirements
- `None` becomes the empty string. Any other value is converted with `str(val)`.
- Skip leading space characters (U+0020). If the first remaining character is one of `=`, `+`, `-`, `@`, tab (`\t`) or carriage return (`\r`), return the original text (leading spaces kept) with a single apostrophe `'` put in front.
- Otherwise return the text unchanged.

## Examples
```python
sanitize_csv_cell('=CMD()')  # -> "'=CMD()"
sanitize_csv_cell('  =1+1')  # -> "'  =1+1"
sanitize_csv_cell('\t=HYPERLINK()')  # -> "'\t=HYPERLINK()"
sanitize_csv_cell('Alice')  # -> 'Alice'
sanitize_csv_cell(None)  # -> ''
```
