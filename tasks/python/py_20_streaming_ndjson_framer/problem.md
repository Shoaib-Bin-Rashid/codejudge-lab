# Task py_20: Chunked UTF-8 NDJSON Stream Framer with Max-Line DoS Cap

## Problem Statement
Implement `class NDJSONFramer(max_line_bytes: int = 65536)`:
- `max_line_bytes <= 0` raises `ValueError`.
- `feed(chunk: bytes) -> list[object]`: ingests arbitrary raw TCP byte chunks (which may split JSON objects OR **multi-byte UTF-8 characters** mid-sequence across chunk boundaries!), emits parsed JSON objects for each complete `\n`-delimited line (ignoring blank/whitespace-only lines and stripping `\r\n`), and buffers incomplete trailing bytes until the next `feed()` or `finish()`.
- **Max-Line DoS Protection:** If any single buffered line (excluding trailing `\r\n` / `\n`) exceeds `max_line_bytes`, raise `ValueError("line exceeds max_line_bytes")` immediately WITHOUT unbounded buffering!
- `finish() -> list[object]`: flushes any remaining buffered non-blank line at EOF; raises `ValueError` on invalid UTF-8 or malformed JSON. Returns `[]` when nothing (or only whitespace) is buffered, and leaves the buffer empty.
- `feed()` also raises `ValueError` when a complete line is not valid UTF-8 or not valid JSON.
- Each emitted item is the `json.loads` result of one line (any JSON value), in stream order. A multi-byte character split across two chunks must decode correctly once its line is complete.
- The cap applies both to a complete line and to buffered data with no newline yet; a line of exactly `max_line_bytes` bytes is allowed. `max_line_bytes` may be passed positionally or by keyword.

## Example
```python
f = NDJSONFramer()
f.feed(b'{"a":1}\n\r\n{"msg":"hel')      # [{"a": 1}]            (blank line skipped, partial line buffered)
f.feed(b'lo"}\r\n[1,2]\n{"n":')          # [{"msg": "hello"}, [1, 2]]
f.feed(b'42}')                           # []
f.finish()                               # [{"n": 42}]
f.finish()                               # []

NDJSONFramer(max_line_bytes=8).feed(b'{"a":123}\n')   # ValueError (9-byte line)
```
