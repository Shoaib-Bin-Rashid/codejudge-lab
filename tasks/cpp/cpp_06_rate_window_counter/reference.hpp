#pragma once
#include <cstddef>
#include <cstdint>
#include <deque>
#include <stdexcept>

class SlidingCounter {
public:
    explicit SlidingCounter(uint64_t window_ms) : window_(window_ms) {
        if (window_ms == 0) throw std::invalid_argument("window_ms must be > 0");
    }

    void record(uint64_t ts_ms) {
        events_.push_back(ts_ms);
        prune(ts_ms);
    }

    std::size_t count(uint64_t now_ms) {
        prune(now_ms);
        std::size_t c = 0;
        for (uint64_t e : events_) {
            if (e <= now_ms && (now_ms - e) < window_) ++c;
        }
        return c;
    }

private:
    uint64_t window_;
    std::deque<uint64_t> events_;

    void prune(uint64_t now_ms) {
        while (!events_.empty() && events_.front() <= now_ms && (now_ms - events_.front()) >= window_) {
            events_.pop_front();
        }
    }
};
