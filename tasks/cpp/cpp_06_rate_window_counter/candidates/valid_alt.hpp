#pragma once
#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <vector>

class SlidingCounter {
public:
    explicit SlidingCounter(uint64_t window_ms) : window_(window_ms) {
        if (window_ms == 0) throw std::invalid_argument("window==0");
    }

    void record(uint64_t ts_ms) { log_.push_back(ts_ms); }

    std::size_t count(uint64_t now_ms) {
        uint64_t cutoff = (now_ms >= window_) ? (now_ms - window_ + 1) : 0;
        std::size_t active = 0;
        for (uint64_t t : log_) {
            if (t >= cutoff && t <= now_ms) ++active;
        }
        return active;
    }

private:
    uint64_t window_;
    std::vector<uint64_t> log_;
};
