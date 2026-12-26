# Task cpp_06: Sliding-Window Event Counter with Unsigned Underflow Protection (C++17)

## Problem Statement
Implement `class SlidingCounter` (header-only, global namespace):
- `explicit SlidingCounter(uint64_t window_ms)`: throws `std::invalid_argument` if `window_ms == 0`.
- `void record(uint64_t ts_ms)`: records an event at monotonic timestamp `ts_ms` and prunes events strictly older than `ts_ms - window_ms` (inclusive window `[max(0, ts_ms - window_ms + 1), ts_ms]`, i.e., event `e` is active iff `ts_ms - e < window_ms`).
- `size_t count(uint64_t now_ms)`: returns count of active events at `now_ms` (events where `e <= now_ms` and `now_ms - e < window_ms`).
- **Critical Edge Case:** When `now_ms < window_ms` (e.g., `now_ms = 5`, `window_ms = 1000`), naive `now_ms - window_ms` in `uint64_t` **underflows to `UINT64_MAX - 994`**, wiping out all valid events!
- **Input domain:** timestamps are non-decreasing across all `record` and `count` calls on one object; several events may share a timestamp and each is counted. Behaviour for a timestamp earlier than one already passed is unspecified.

## Example
With `SlidingCounter sc(10)`: `record(3)`, `record(7)`, then `count(7)` -> `2`, `count(12)` -> `2` (`12 - 3 = 9 < 10`), `count(13)` -> `1` (`13 - 3 = 10` is not `< 10`), `count(17)` -> `0`.
