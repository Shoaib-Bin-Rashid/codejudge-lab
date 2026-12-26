# Luhn Checksum Validator

## Task
Validate a number string with the Luhn checksum.

Use only the Python standard library and define exactly this interface:

```python
def is_valid_luhn(num: str) -> bool
```

## Requirements
- Spaces and hyphens are separators and are ignored.
- After removing them the string must consist only of decimal digits and contain at least two digits; otherwise return `False` (this covers the empty string, a single digit and letters).
- Checksum: starting from the rightmost digit and moving left, double every second digit; if a doubled value is greater than 9 subtract 9. Add all digits. The number is valid when the sum is divisible by 10.
- The return value is the `bool` `True` or `False`.

## Examples
```python
is_valid_luhn('79927398713')  # -> True
is_valid_luhn('79927398710')  # -> False
is_valid_luhn('00')  # -> True
is_valid_luhn('0')  # -> False
```
