# Strict .env Key-Value Parser

## Task
Parse the text of a `.env` file into a dictionary.

Use only the Python standard library and define exactly this interface:

```python
def parse_env(text: str) -> dict[str, str]
```

## Requirements
- Process the text line by line. Strip each line; skip blank lines and lines whose first character is `#`.
- Every other line must contain `=`. Split at the first `=` only, so the value may itself contain `=` (`URL=a=b` gives `{'URL': 'a=b'}`).
- The key is the part before `=` with surrounding whitespace removed. Keys made of ASCII letters, digits and `_` (not starting with a digit) must be accepted; an empty key raises `ValueError`.
- The value is the part after `=` with surrounding whitespace removed. If it is wrapped in a matching pair of double or single quotes, remove that one pair.
- A non-blank, non-comment line without `=` raises `ValueError`; it is not skipped.
- Empty text returns `{}`.

## Examples
```python
parse_env('A=1\n# comment\nB=two')  # -> {'A': '1', 'B': 'two'}
parse_env('K="hello world"')  # -> {'K': 'hello world'}
parse_env('URL=a=b')  # -> {'URL': 'a=b'}
parse_env('BROKEN_LINE')  # raises ValueError
```
