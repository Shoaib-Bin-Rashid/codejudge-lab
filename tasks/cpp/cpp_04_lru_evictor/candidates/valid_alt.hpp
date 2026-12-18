#pragma once
#include <cstddef>
#include <cstdint>
#include <optional>
#include <stdexcept>
#include <string>
#include <unordered_map>

class LruCache {
public:
    explicit LruCache(std::size_t cap) : cap_(cap) {
        if (cap == 0) throw std::invalid_argument("cap==0");
    }

    void put(const std::string& k, int v) {
        auto it = map_.find(k);
        if (it != map_.end()) {
            it->second = {v, ++tick_};
            return;
        }
        if (map_.size() == cap_) {
            auto victim = map_.begin();
            for (auto cur = map_.begin(); cur != map_.end(); ++cur) {
                if (cur->second.second < victim->second.second) victim = cur;
            }
            map_.erase(victim);
        }
        map_[k] = {v, ++tick_};
    }

    std::optional<int> get(const std::string& k) {
        auto it = map_.find(k);
        if (it == map_.end()) return std::nullopt;
        it->second.second = ++tick_;
        return it->second.first;
    }

    std::optional<int> peek(const std::string& k) const {
        auto it = map_.find(k);
        if (it == map_.end()) return std::nullopt;
        return it->second.first;
    }

    bool erase(const std::string& k) { return map_.erase(k) > 0; }
    std::size_t size() const { return map_.size(); }

private:
    std::size_t cap_;
    uint64_t tick_ = 0;
    std::unordered_map<std::string, std::pair<int, uint64_t>> map_;
};
