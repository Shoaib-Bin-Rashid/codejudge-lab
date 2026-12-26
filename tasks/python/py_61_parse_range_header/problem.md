# HTTP Single Byte-Range Parser

## Task
Parse an HTTP `Range` header that contains a single byte range, for a resource of `total` bytes. Return the inclusive byte positions `(start, end)`.

Use only the Python standard library and define exactly this interface:

```python
def parse_range(hdr: str, total: int) -> tuple[int, int]
```

## Requirements
- `bytes=A-B`: return `(A, min(B, total - 1))`.
- `bytes=A-`: return `(A, total - 1)`.
- `bytes=-N` (suffix range): return the last `N` bytes, `(max(0, total - N), total - 1)`.
- Raise `ValueError` when the range cannot be satisfied: `A` greater than the (clamped) end as in `bytes=50-10`, or `A >= total`.
- Raise `ValueError` for a header that does not have the form `bytes=<digits>-<digits>`, for `bytes=-`, for a suffix length of 0, and for `total <= 0`.

## Examples
```python
parse_range('bytes=0-9', 100)  # -> (0, 9)
parse_range('bytes=50-', 100)  # -> (50, 99)
parse_range('bytes=5-999', 10)  # -> (5, 9)
parse_range('bytes=-10', 100)  # -> (90, 99)
parse_range('bytes=50-10', 100)  # raises ValueError
```
