# Failure Analysis — py_20_streaming_ndjson_framer

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Calls `chunk.decode("utf-8")` on each incoming byte chunk independently, throwing `UnicodeDecodeError` whenever a TCP boundary splits a multi-byte UTF-8 sequence (such as `€` = `0xE2 0x82 0xAC`).
2. Checks `max_line_bytes` only after `\n` arrives, allowing a malicious client to OOM the server by streaming gigabytes with no newline.

## Why Naive Tests Miss It
- ASCII chunk splits, blank lines, CRLF handling, and terminated oversized lines all pass (`6/8` tests pass).

## Failing Benchmark Tests
- `test_multibyte_utf8_split_across_chunk_boundary`
- `test_oversized_unterminated_chunk_rejected_immediately`

## Engineering Fix
Frame on raw `bytes` (`b"\n"`), enforce `max_line_bytes` on the live byte buffer before every return, and decode UTF-8 strictly per complete line.
