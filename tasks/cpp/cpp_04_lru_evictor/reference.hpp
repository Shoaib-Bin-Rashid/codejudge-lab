#pragma once
#include <cstddef>
#include <list>
#include <optional>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>

class LruCache {
public:
    explicit LruCache(std::size_t cap) : cap_(cap) {
        if (cap == 0) throw std::invalid_argument("cap must be > 0");
    }

    void put(const std::string& k, int v) {
        auto it = index_.find(k);
        if (it != index_.end()) {
            it->second->second = v;
            items_.splice(items_.begin(), items_, it->second);
            return;
        }
        if (items_.size() == cap_) {
            const std::string& victim = items_.back().first;
            index_.erase(victim);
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
        auto it = index_.find(k);
        if (it == index_.end()) return false;
        items_.erase(it->second);
        index_.erase(it);
        return true;
    }

    std::size_t size() const { return items_.size(); }

private:
    std::size_t cap_;
    std::list<std::pair<std::string, int>> items_;
    std::unordered_map<std::string, decltype(items_)::iterator> index_;
};
