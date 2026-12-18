#pragma once
#include <algorithm>
#include <cstdint>
#include <stdexcept>
#include <utility>
#include <vector>

struct Interval {
    int64_t start;
    int64_t end;
};

inline int max_concurrent_overlap(const std::vector<Interval>& intervals) {
    std::vector<std::pair<int64_t, int>> events;
    events.reserve(intervals.size() * 2);
    for (const auto& iv : intervals) {
        if (iv.start >= iv.end) throw std::invalid_argument("start must be < end");
        events.emplace_back(iv.start, +1);
        events.emplace_back(iv.end, -1);
    }
    // Sort by time asc, and on ties process END (-1) BEFORE START (+1) for half-open [s, e)!
    std::sort(events.begin(), events.end(), [](const auto& a, const auto& b) {
        if (a.first != b.first) return a.first < b.first;
        return a.second < b.second;
    });
    int cur = 0;
    int best = 0;
    for (const auto& ev : events) {
        cur += ev.second;
        if (cur > best) best = cur;
    }
    return best;
}
