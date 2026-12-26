# Task `cpp_15_monotonic_percentile_tracker`: Overflow-Safe Monotonic Latency Percentile Tracker

## Problem Statement
Implement `class MonotonicLatencyTracker` (header-only, global namespace, default-constructible) in C++17 that records `(timestamp_ns, latency_ns)` telemetry events and computes overflow-safe mean and exact nearest-rank percentiles (`p50`, `p95`, `p99`, `p100`).

## Functional Requirements
1. `void record(std::uint64_t timestamp_ns, std::uint64_t latency_ns)`
   - Enforce monotonic timestamps: if `count() > 0` and `timestamp_ns < last_timestamp_ns`, throw `std::invalid_argument` without mutating state.
   - Equal timestamps (`timestamp_ns == last_timestamp_ns`) are allowed.
2. `std::size_t count() const` returns total recorded events.
3. `std::uint64_t percentile(int p) const`
   - `p` must be in `[1, 100]`; otherwise throw `std::invalid_argument` (this check comes first).
   - If `count() == 0`, throw `std::runtime_error`.
   - Compute exact **nearest-rank** 1-based ordinal `rank = ceil(p * N / 100) = (p * N + 99) / 100` using integer arithmetic (never floating-point rounding or index `N` out-of-bounds), returning `sorted[rank - 1]`, where `sorted` is all recorded latencies in ascending order and `N = count()`.
4. `double mean() const`
   - If `count() == 0`, throw `std::runtime_error`.
   - Returns the arithmetic mean of all recorded latencies.
   - Must NOT overflow `uint64_t` even when the sum of the samples exceeds `UINT64_MAX` (e.g. three samples of `1e19`); use incremental Welford's online mean or `long double` / overflow-safe accumulation. The result must be accurate to a relative error below `1e-9`.

## Example
After `record(100, 10)`, `record(100, 20)`, `record(200, 30)`, `record(300, 40)`: `count() == 4`, `mean() == 25.0`, `percentile(50) == 20` (rank 2), `percentile(51) == 30` (rank 3), `percentile(1) == 10`, `percentile(100) == 40`. `record(299, 5)` then throws `std::invalid_argument` and `count()` stays `4`.
