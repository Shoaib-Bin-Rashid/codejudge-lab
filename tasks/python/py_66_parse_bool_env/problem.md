# Strict Boolean Environment Flag Parser

## Task
Interpret the text of an environment variable as a boolean flag.

Use only the Python standard library and define exactly this interface:

```python
def parse_bool(raw: str | None, default: bool = False) -> bool
```

## Requirements
- If `raw` is `None`, empty or only whitespace, return `default`.
- Otherwise strip whitespace and compare case-insensitively: `1`, `true`, `yes`, `on` give `True`; `0`, `false`, `no`, `off` give `False`.
- Any other value (for example `maybe`) raises `ValueError`.

## Examples
```python
parse_bool('YES')  # -> True
parse_bool('false')  # -> False
parse_bool(None, True)  # -> True
parse_bool('', False)  # -> False
parse_bool('maybe')  # raises ValueError
```
