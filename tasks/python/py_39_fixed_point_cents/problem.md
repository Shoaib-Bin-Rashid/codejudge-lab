# Exact Decimal Dollar-to-Cents Parser

## Task
Convert a decimal dollar amount written as text into an exact integer number of cents.

Use only the Python standard library and define exactly this interface:

```python
def dollars_to_cents(raw: str) -> int
```

## Requirements
- Accepted input, after removing surrounding whitespace: an optional sign, one or more digits, and optionally a decimal point followed by one or two digits (`10`, `1.5`, `-2.50`).
- The conversion must be exact; binary floating-point rounding is not acceptable (`19.99` is `1999`, not `1998`).
- Raise `ValueError` if the amount has more than two digits after the decimal point (for example `1.234`).
- Raise `ValueError` if `raw` is not a `str`, is empty or blank, or is not a number.

## Examples
```python
dollars_to_cents('19.99')  # -> 1999
dollars_to_cents('1.5')  # -> 150
dollars_to_cents('-2.50')  # -> -250
dollars_to_cents('1.234')  # raises ValueError
```
