#pragma once
#include <algorithm>
#include <cstdint>
#include <queue>
#include <stdexcept>
#include <vector>

struct Interval {
    int64_t start;
    int64_t end;
};

inline int max_concurrent_overlap(const std::vector<Interval>& intervals) {
    for (const auto& iv : intervals) {
        if (iv.start >= iv.end) throw std::invalid_argument("invalid interval");
    }
    auto sorted = intervals;
    std::sort(sorted.begin(), sorted.end(), [](const Interval& a, const Interval& b) {
        return a.start < b.start;
    });
    std::priority_queue<int64_t, std::vector<int64_t>, std::greater<int64_t>> min_ends;
    int peak = 0;
    for (const auto& iv : sorted) {
        while (!min_ends.empty() && min_ends.top() <= iv.start) {
            min_ends.pop();
        }
        min_ends.push(iv.end);
        if (static_cast<int>(min_ends.size()) > peak) peak = static_cast<int>(min_ends.size());
    }
    return peak;
}
