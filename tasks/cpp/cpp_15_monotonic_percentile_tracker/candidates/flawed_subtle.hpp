#pragma once

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <vector>

class MonotonicLatencyTracker {
public:
    void record(std::uint64_t timestamp_ns, std::uint64_t latency_ns) {
        if (!samples_.empty() && timestamp_ns < last_ts_) {
            throw std::invalid_argument("Non-monotonic timestamp rejected");
        }
        last_ts_ = timestamp_ns;
        samples_.push_back(latency_ns);
        // BUG 1: raw uint64_t sum wraps around modulo 2^64 on large values near 1e19
        raw_sum_ += latency_ns;
    }

    std::size_t count() const { return samples_.size(); }

    std::uint64_t percentile(int p) const {
        if (p < 1 || p > 100) {
            throw std::invalid_argument("Percentile must be in [1, 100]");
        }
        if (samples_.empty()) {
            throw std::runtime_error("No samples recorded");
        }
        std::vector<std::uint64_t> sorted = samples_;
        std::sort(sorted.begin(), sorted.end());
        // BUG 2: integer floor (p * n / 100) instead of ceil((p * n) / 100) - 1 shifts nearest-rank downward
        std::size_t idx = (static_cast<std::size_t>(p) * sorted.size()) / 100U;
        if (idx >= sorted.size()) {
            idx = sorted.size() - 1U;
        }
        return sorted[idx];
    }

    double mean() const {
        if (samples_.empty()) {
            throw std::runtime_error("No samples recorded");
        }
        return static_cast<double>(raw_sum_) / static_cast<double>(samples_.size());
    }

private:
    std::vector<std::uint64_t> samples_;
    std::uint64_t last_ts_ = 0;
    std::uint64_t raw_sum_ = 0;
};
