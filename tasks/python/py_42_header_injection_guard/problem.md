# CRLF Header Injection Guard

## Task
Validate a string before it is written as an HTTP header value.

Use only the Python standard library and define exactly this interface:

```python
def safe_header_value(val: str) -> str
```

## Requirements
- If `val` is not a `str`, or contains a carriage return (`\r`), a line feed (`\n`) or a NUL character (`\x00`) anywhere, raise `ValueError`. Such values are rejected, never repaired.
- Otherwise return `val` with leading and trailing whitespace removed.

## Examples
```python
safe_header_value(' ok ')  # -> 'ok'
safe_header_value('application/json')  # -> 'application/json'
safe_header_value('ok\rX-Evil: 1')  # raises ValueError
safe_header_value('ok\nX-Evil: 1')  # raises ValueError
```
