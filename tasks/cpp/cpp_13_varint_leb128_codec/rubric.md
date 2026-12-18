# Grading Rubric — cpp_13_varint_leb128_codec (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| 64-bit overflow rejection (10th byte `> 0x01` & `>10` bytes) | 45 | Throws `std::overflow_error` without UB bit-shift or silent truncation |
| Exact `0`..`UINT64_MAX` round-trip | 35 | Encodes/decodes 0, multi-byte values, and 10-byte `UINT64_MAX` accurately |
| Truncated & empty input errors | 20 | Throws `std::runtime_error` on missing terminator or empty buffer |
