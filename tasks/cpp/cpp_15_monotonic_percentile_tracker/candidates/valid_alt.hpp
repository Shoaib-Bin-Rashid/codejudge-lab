#pragma once

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <vector>

class MonotonicLatencyTracker {
public:
    void record(std::uint64_t timestamp_ns, std::uint64_t latency_ns) {
        if (has_ts_ && timestamp_ns < last_ts_) {
            throw std::invalid_argument("Timestamp regressed");
        }
        has_ts_ = true;
        last_ts_ = timestamp_ns;
        // Maintain sorted insertion order for O(1) percentile reads
        auto it = std::lower_bound(sorted_.begin(), sorted_.end(), latency_ns);
        sorted_.insert(it, latency_ns);
    }

    std::size_t count() const { return sorted_.size(); }

    std::uint64_t percentile(int p) const {
        if (p < 1 || p > 100) {
            throw std::invalid_argument("p out of range [1, 100]");
        }
        if (sorted_.empty()) {
            throw std::runtime_error("Empty tracker");
        }
        const std::size_t n = sorted_.size();
        const std::size_t rank = (static_cast<std::size_t>(p) * n + 99U) / 100U;
        return sorted_[rank - 1U];
    }

    double mean() const {
        if (sorted_.empty()) {
            throw std::runtime_error("Empty tracker");
        }
        // Divide-before-sum / long double accumulation avoids uint64_t overflow
        long double acc = 0.0L;
        const long double inv_n = 1.0L / static_cast<long double>(sorted_.size());
        for (std::uint64_t v : sorted_) {
            acc += static_cast<long double>(v) * inv_n;
        }
        return static_cast<double>(acc);
    }

private:
    std::vector<std::uint64_t> sorted_;
    bool has_ts_ = false;
    std::uint64_t last_ts_ = 0;
};
