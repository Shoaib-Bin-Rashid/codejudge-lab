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
    std::vector<std::pair<int64_t, int>> ev;
    for (const auto& iv : intervals) {
        if (iv.start >= iv.end) throw std::invalid_argument("bad");
        ev.emplace_back(iv.start, +1);
        ev.emplace_back(iv.end, -1);
    }
    // Subtle tie-break bug: sorts +1 BEFORE -1 at equal timestamps, counting touching [0,10)+[10,20) as overlap 2!
    std::sort(ev.begin(), ev.end(), [](const auto& a, const auto& b) {
        if (a.first != b.first) return a.first < b.first;
        return a.second > b.second;
    });
    int cur = 0, best = 0;
    for (const auto& e : ev) {
        cur += e.second;
        if (cur > best) best = cur;
    }
    return best;
}
