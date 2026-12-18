# Task cpp_10: Half-Open Interval Peak Concurrency Sweep (C++17)

## Problem Statement
Given a vector of half-open intervals `Interval { int64_t start; int64_t end; }` (`start < end`, else throw `std::invalid_argument`):
Implement `int max_concurrent_overlap(const std::vector<Interval>& intervals)`:
- Returns the maximum number of intervals simultaneously active at any point in time (`0` if empty).
- **Half-Open Semantics `[start, end)`:** Intervals `[0, 10)` and `[10, 20)` touch at `10` and DO NOT overlap (peak concurrency is `1`, NOT `2`!).
