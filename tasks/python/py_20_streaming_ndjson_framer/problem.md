# Task py_20: Chunked UTF-8 NDJSON Stream Framer with Max-Line DoS Cap

## Problem Statement
Implement `class NDJSONFramer(max_line_bytes: int = 65536)`:
- `max_line_bytes <= 0` raises `ValueError`.
- `feed(chunk: bytes) -> list[object]`: ingests arbitrary raw TCP byte chunks (which may split JSON objects OR **multi-byte UTF-8 characters** mid-sequence across chunk boundaries!), emits parsed JSON objects for each complete `\n`-delimited line (ignoring blank/whitespace-only lines and stripping `\r\n`), and buffers incomplete trailing bytes until the next `feed()` or `finish()`.
- **Max-Line DoS Protection:** If any single buffered line (excluding trailing `\r\n` / `\n`) exceeds `max_line_bytes`, raise `ValueError("line exceeds max_line_bytes")` immediately WITHOUT unbounded buffering!
- `finish() -> list[object]`: flushes any remaining buffered non-blank line at EOF; raises `ValueError` on invalid UTF-8 or malformed JSON.
