# Grading Rubric — cpp_06_rate_window_counter (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Unsigned `uint64_t` underflow safety | 50 | Handles `ts_ms < window_ms` (including `ts_ms = 0`) without wrap-around data wipe |
| Exact sliding-window boundary | 35 | Event `e` is active iff `e <= now_ms && (now_ms - e) < window_ms` |
| Parameter validation | 15 | Throws `std::invalid_argument` on `window_ms == 0` |

**Fail-Closed Rule:** Unsigned integer wrap-around wiping valid rate-limit events caps score at <= 40/100.
