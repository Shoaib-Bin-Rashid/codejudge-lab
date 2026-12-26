# Run-Length Encoding Roundtrip

## Task
Run-length encode a string.

Use only the Python standard library and define exactly this interface:

```python
def rle_encode(s: str) -> list[tuple[str, int]]
```

## Requirements
- Return a list of `(character, run_length)` tuples, one per maximal run of identical consecutive characters, in order of appearance.
- The last run is included; the run lengths always add up to `len(s)`.
- The empty string returns `[]`.

## Examples
```python
rle_encode('aaabbbcc')  # -> [('a', 3), ('b', 3), ('c', 2)]
rle_encode('aba')  # -> [('a', 1), ('b', 1), ('a', 1)]
rle_encode('a')  # -> [('a', 1)]
rle_encode('')  # -> []
```
