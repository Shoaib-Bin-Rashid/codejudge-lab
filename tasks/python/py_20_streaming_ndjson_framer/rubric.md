# Grading Rubric — py_20_streaming_ndjson_framer (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Byte-level framing (split multi-byte UTF-8 safe) | 40 | Buffers raw bytes until `\n` delimiter so mid-character chunk splits never raise `UnicodeDecodeError` |
| Immediate max-line DoS cap | 30 | Rejects unterminated buffered lines exceeding `max_line_bytes` before `\n` arrives |
| Chunk reassembly & EOF `finish()` | 20 | Handles CRLF, blank lines, and trailing unterminated final record cleanly |
| Validation errors | 10 | Raises `ValueError` on malformed JSON, invalid UTF-8, and `max_line_bytes <= 0` |
