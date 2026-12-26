# Strict 6-Digit Hex Color Normalizer

## Task
Normalise a CSS hex colour to the lower-case six-digit form `#rrggbb`.

Use only the Python standard library and define exactly this interface:

```python
def norm_hex_color(c: str) -> str
```

## Requirements
- Strip surrounding whitespace.
- `#RRGGBB` (six hex digits, any letter case) is returned in lower case.
- `#RGB` (three hex digits) is expanded by doubling each digit and returned in lower case (`#F0A` becomes `#ff00aa`).
- Any other input (wrong length such as `#12345`, missing `#`, non-hex characters) raises `ValueError`.

## Examples
```python
norm_hex_color('#ABCDEF')  # -> '#abcdef'
norm_hex_color('#F0A')  # -> '#ff00aa'
norm_hex_color(' #112233 ')  # -> '#112233'
norm_hex_color('#12345')  # raises ValueError
```
