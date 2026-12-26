# Failure Analysis — `cpp_14_bloom_filter_double_hash`

## Defect Summary
`candidates/flawed_subtle.hpp` passes the ASCII membership, bit-count, valid-merge, and clear checks (`7/9` checks pass), yet fails two production systems invariants:
1. **Embedded NUL Truncation:** Passing `key.c_str()` into a NUL-terminated hash loop treats `"prefix\0secret_a"` and `"prefix\0secret_b"` identically, creating a 100% false-positive rate for binary-framed keys sharing a prefix.
2. **Silent Parameter Mismatch on `merge()`:** Merging a 2048-bit or 3-hash filter into a 4096-bit 5-hash filter corrupts bit positions silently instead of throwing `std::invalid_argument`.

## Failing Benchmark Tests
- `binary_embedded_nul_distinct`
- `reject_mismatched_merge`
