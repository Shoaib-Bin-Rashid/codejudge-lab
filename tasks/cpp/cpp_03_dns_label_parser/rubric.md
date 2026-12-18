# Grading Rubric — cpp_03_dns_label_parser (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Compression pointer cycle defense | 35 | Throws `std::runtime_error` on self-loops and multi-hop cycles without hanging |
| RFC 1035 header & length enforcement | 30 | Rejects reserved label bits (`0x40`/`0x80`) and names exceeding 253 bytes |
| Valid compressed & root parsing | 20 | Accurately resolves standard names, compressed tails, and root (`0x00`) |
| Truncation & bounds safety | 15 | Throws on out-of-bounds offsets, truncated pointers, or missing null terminator |

**Fail-Closed Rule:** Silently returning partial names on malformed/cyclic packets caps score at <= 45/100.
