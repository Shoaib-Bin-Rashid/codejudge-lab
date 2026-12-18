# Evaluation Rubric — `cpp_15_monotonic_percentile_tracker`

| Criterion | Weight | Pass Criteria | Fail-Closed Trigger |
| :--- | :---: | :--- | :--- |
| Monotonic Timestamp Guard | 20% | Allows `t >= last_ts`; rejects `t < last_ts` with `std::invalid_argument` and no mutation | Accepting backward clock jumps or corrupting count |
| Empty & Range Bounds Validation | 20% | Rejects empty queries (`std::runtime_error`) and `p` outside `[1, 100]` (`std::invalid_argument`) | Undefined behavior / out-of-bounds read on empty input |
| Exact Nearest-Rank Formula | 30% | Uses integer `ceil(p * N / 100) - 1` (`(p * N + 99) / 100 - 1`) | Off-by-one floor indexing (`p * N / 100`) shifting percentiles upward |
| Overflow-Safe Mean Computation | 30% | Computes accurate mean for values whose sum exceeds `UINT64_MAX` (e.g. Welford's algorithm) | Unsigned 64-bit accumulator wrap-around |

## Verdict Policy
- `uint64_t` mean overflow OR off-by-one percentile indexing caps the score at `<= 40/100` (`FAIL`).
