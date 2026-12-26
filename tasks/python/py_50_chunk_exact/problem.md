# Deterministic List Chunker

## Task
Split a list into consecutive chunks of `size` elements.

Use only the Python standard library and define exactly this interface:

```python
def chunk_list(items: list, size: int) -> list[list]
```

## Requirements
- Chunks keep the original order. Every chunk has exactly `size` elements except possibly the last one, which holds the remaining elements and must not be dropped.
- An empty list returns `[]`.
- `size <= 0` raises `ValueError`.

## Examples
```python
chunk_list([1, 2, 3, 4, 5], 2)  # -> [[1, 2], [3, 4], [5]]
chunk_list([1, 2, 3, 4], 2)  # -> [[1, 2], [3, 4]]
chunk_list([], 3)  # -> []
chunk_list([1], 0)  # raises ValueError
```
