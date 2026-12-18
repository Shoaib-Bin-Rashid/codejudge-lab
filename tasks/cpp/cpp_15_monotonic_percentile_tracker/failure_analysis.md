# Failure Analysis — `cpp_15_monotonic_percentile_tracker`

## Defect Summary
`candidates/flawed_subtle.hpp` passes 9/11 basic monotonicity, range, empty-guard, and small-value mean checks (`81.8%`), yet fails two high-impact numerical correctness invariants:
1. **Unsigned 64-Bit Accumulator Wrap-Around:** Summing three `1e19` nanosecond samples wraps `uint64_t` modulo `2^64`, reporting a drastically understated mean instead of `1e19`.
2. **Off-by-One Floor Percentile Index:** Using `(p * N) / 100` instead of `ceil(p * N / 100) - 1` returns `40` instead of `30` for `p60` on `[10, 20, 30, 40, 50]` and `20` instead of `10` for `p20`.

## Failing Benchmark Tests & Remediation
Caught deterministically by `exact_nearest_rank` and `overflow_safe_large_mean`.
