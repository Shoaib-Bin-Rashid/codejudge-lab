# Strict CSV Row-to-Dict Zip

## Task
Combine a CSV header row and a data row into a dictionary, refusing rows that do not line up.

Use only the Python standard library and define exactly this interface:

```python
def zip_row(headers: list[str], values: list[str]) -> dict[str, str]
```

## Requirements
- If `headers` and `values` have different lengths, raise `ValueError`.
- If `headers` contains the same name more than once, raise `ValueError`.
- Otherwise return a dict mapping each header to the value at the same position. Empty-string values are kept. Two empty lists give `{}`.

## Examples
```python
zip_row(['a', 'b'], ['1', '2'])  # -> {'a': '1', 'b': '2'}
zip_row(['x', 'y'], ['0', ''])  # -> {'x': '0', 'y': ''}
zip_row(['a'], ['1', '2'])  # raises ValueError
zip_row(['a', 'a'], ['1', '2'])  # raises ValueError
```
