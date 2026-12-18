#pragma once
#include <cstddef>
#include <cstdint>
#include <deque>
#include <stdexcept>

class SlidingCounter {
public:
    explicit SlidingCounter(uint64_t window_ms) : window_(window_ms) {
        if (window_ms == 0) throw std::invalid_argument("window==0");
    }

    void record(uint64_t ts_ms) {
        events_.push_back(ts_ms);
        // Subtle C++ uint64_t underflow bug!
        // When ts_ms < window_, `ts_ms - window_` wraps to ~18 quintillion, popping ALL events!
        uint64_t cutoff = ts_ms - window_ + 1;
        while (!events_.empty() && events_.front() < cutoff) {
            events_.pop_front();
        }
    }

    std::size_t count(uint64_t now_ms) {
        uint64_t cutoff = now_ms - window_ + 1;
        while (!events_.empty() && events_.front() < cutoff) {
            events_.pop_front();
        }
        return events_.size();
    }

private:
    uint64_t window_;
    std::deque<uint64_t> events_;
};
