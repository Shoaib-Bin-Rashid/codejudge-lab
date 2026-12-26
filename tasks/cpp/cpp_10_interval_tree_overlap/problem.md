# Task cpp_10: Half-Open Interval Peak Concurrency Sweep (C++17)

## Problem Statement
Header-only, global namespace. Define `struct Interval { int64_t start; int64_t end; };` as a plain aggregate with exactly these two fields in this order (it is brace-initialized as `Interval{start, end}`). Given a vector of half-open intervals (every interval must satisfy `start < end`; if any interval has `start >= end`, throw `std::invalid_argument`):
Implement `int max_concurrent_overlap(const std::vector<Interval>& intervals)`:
- Returns the maximum number of intervals simultaneously active at any point in time (`0` if empty).
- **Half-Open Semantics `[start, end)`:** Intervals `[0, 10)` and `[10, 20)` touch at `10` and DO NOT overlap (peak concurrency is `1`, NOT `2`!). Identical intervals each count separately; negative coordinates are allowed.

## Examples
- `{{0, 10}, {10, 20}}` -> `1`; `{{0, 10}, {5, 15}, {8, 12}}` -> `3`; `{{0, 10}, {0, 10}, {10, 20}, {10, 20}}` -> `2`.
- `{{5, 5}}` and `{{10, 5}}` throw `std::invalid_argument`.
