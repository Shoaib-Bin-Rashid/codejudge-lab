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
        // Welford's online mean avoids uint64_t sum overflow on large nanosecond values
        const double delta = static_cast<double>(latency_ns) - mean_;
        mean_ += delta / static_cast<double>(samples_.size());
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
        const std::size_t n = sorted.size();
        const std::size_t rank = (static_cast<std::size_t>(p) * n + 99U) / 100U;
        const std::size_t idx = rank == 0 ? 0 : rank - 1U;
        return sorted[idx];
    }

    double mean() const {
        if (samples_.empty()) {
            throw std::runtime_error("No samples recorded");
        }
        return mean_;
    }

private:
    std::vector<std::uint64_t> samples_;
    std::uint64_t last_ts_ = 0;
    double mean_ = 0.0;
};
