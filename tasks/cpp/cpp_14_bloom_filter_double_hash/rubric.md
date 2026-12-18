# Evaluation Rubric — `cpp_14_bloom_filter_double_hash`

| Criterion | Weight | Pass Criteria | Fail-Closed Trigger |
| :--- | :---: | :--- | :--- |
| Parameter Validation & Bit Management | 20% | Rejects `num_bits == 0` / `num_hashes == 0`; accurate `bit_count()` & `clear()` | Division by zero or stale bits after `clear()` |
| Zero False Negatives & Double Hashing | 25% | All inserted keys report `possibly_contains() == true` with odd secondary step | False negatives or degenerate probe loops |
| Binary Key Safety (Embedded NUL) | 30% | Hashes exact `key.size()` bytes via `key.data()` | Truncating binary strings at `'\0'` via `c_str()` |
| Strict Merge Compatibility | 25% | Throws `std::invalid_argument` on mismatched `num_bits` or `num_hashes` | Silently merging incompatible filters |

## Verdict Policy
- Truncating embedded NUL bytes OR silently merging incompatible filters caps the score at `<= 40/100` (`FAIL`).
