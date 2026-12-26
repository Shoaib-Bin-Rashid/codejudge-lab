# Strict Boolean/Null/Int Scalar Parser

## Task
Convert the text of a configuration scalar into `None`, a `bool`, an `int` or a `str`.

Use only the Python standard library and define exactly this interface:

```python
def parse_scalar(raw: str)
```

## Requirements
- Strip surrounding whitespace first.
- Compared case-insensitively: `null`, `none`, `~` and the empty string give `None`; `true` gives `True`; `false` gives `False` (so `NULL` and `True` are recognised).
- Otherwise, text consisting of decimal digits with an optional leading sign gives the corresponding `int`.
- Anything else is returned as the stripped string.

## Examples
```python
parse_scalar('True')  # -> True
parse_scalar('NULL')  # -> None
parse_scalar('~')  # -> None
parse_scalar('42')  # -> 42
parse_scalar('abc')  # -> 'abc'
```
