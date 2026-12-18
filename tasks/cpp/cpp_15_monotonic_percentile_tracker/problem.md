# Task `cpp_15_monotonic_percentile_tracker`: Overflow-Safe Monotonic Latency Percentile Tracker

## Problem Statement
Implement `MonotonicLatencyTracker` in C++17 that records `(timestamp_ns, latency_ns)` telemetry events and computes overflow-safe mean and exact nearest-rank percentiles (`p50`, `p95`, `p99`, `p100`).

## Functional Requirements
1. `void record(std::uint64_t timestamp_ns, std::uint64_t latency_ns)`
   - Enforce monotonic timestamps: if `count() > 0` and `timestamp_ns < last_timestamp_ns`, throw `std::invalid_argument` without mutating state.
   - Equal timestamps (`timestamp_ns == last_timestamp_ns`) are allowed.
2. `std::size_t count() const` returns total recorded events.
3. `std::uint64_t percentile(int p) const`
   - `p` must be in `[1, 100]`; otherwise throw `std::invalid_argument`.
   - If `count() == 0`, throw `std::runtime_error`.
   - Compute exact **nearest-rank** 1-based ordinal `rank = ceil(p * N / 100) = (p * N + 99) / 100` using integer arithmetic (never floating-point rounding or index `N` out-of-bounds), returning `sorted[rank - 1]`.
4. `double mean() const`
   - If `count() == 0`, throw `std::runtime_error`.
   - Must NOT overflow `uint64_t` even when multiple samples are near `1e18` (use incremental Welford's online mean or `long double` / overflow-safe accumulation).
