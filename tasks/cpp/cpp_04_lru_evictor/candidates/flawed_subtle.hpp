#pragma once
#include <cstddef>
#include <list>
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
        auto it = index_.find(k);
        if (it != index_.end()) {
            // Subtle bug 1: updates value in place WITHOUT moving key to MRU!
            it->second->second = v;
            return;
        }
        if (items_.size() == cap_) {
            index_.erase(items_.back().first);
            items_.pop_back();
        }
        items_.emplace_front(k, v);
        index_[k] = items_.begin();
    }

    std::optional<int> get(const std::string& k) {
        auto it = index_.find(k);
        if (it == index_.end()) return std::nullopt;
        items_.splice(items_.begin(), items_, it->second);
        return it->second->second;
    }

    std::optional<int> peek(const std::string& k) const {
        auto it = index_.find(k);
        if (it == index_.end()) return std::nullopt;
        return it->second->second;
    }

    bool erase(const std::string& k) {
        // Subtle bug 2: erases from map without erasing from list -> capacity leak!
        return index_.erase(k) > 0;
    }

    std::size_t size() const { return index_.size(); }

private:
    std::size_t cap_;
    std::list<std::pair<std::string, int>> items_;
    std::unordered_map<std::string, decltype(items_)::iterator> index_;
};
