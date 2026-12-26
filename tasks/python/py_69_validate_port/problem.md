# TCP/UDP Port Validator

## Task
Validate a TCP/UDP port number supplied as an `int` or as a string of decimal digits.

Use only the Python standard library and define exactly this interface:

```python
def validate_port(raw: object) -> int
```

## Requirements
- Return the port as an `int` when it is in the range 1 to 65535 inclusive.
- A `bool` (`True` or `False`) is not a port and raises `ValueError`, even though `bool` is a subclass of `int`.
- Values outside the range (0, negative numbers, 65536 and above) raise `ValueError`.
- Values that are not numeric (for example `None` or `'http'`) raise `ValueError`.

## Examples
```python
validate_port(80)  # -> 80
validate_port('443')  # -> 443
validate_port(65535)  # -> 65535
validate_port(True)  # raises ValueError
validate_port(0)  # raises ValueError
```
