#pragma once
#include <cstddef>
#include <new>
#include <stdexcept>
#include <unordered_set>
#include <vector>

class SlabPool {
public:
    explicit SlabPool(std::size_t cap) : cap_(cap) {
        if (cap == 0) throw std::invalid_argument("cap==0");
        for (std::size_t i = 0; i < cap; ++i) free_.push_back(static_cast<int>(i));
    }

    int allocate() {
        if (free_.empty()) throw std::bad_alloc();
        int id = free_.back();
        free_.pop_back();
        active_.insert(id);
        return id;
    }

    void deallocate(int slot) {
        if (slot < 0 || static_cast<std::size_t>(slot) >= cap_) throw std::out_of_range("oob");
        if (active_.erase(slot) == 0) throw std::logic_error("double free");
        free_.push_back(slot);
    }

    std::size_t available() const { return free_.size(); }
    std::size_t used() const { return active_.size(); }

private:
    std::size_t cap_;
    std::vector<int> free_;
    std::unordered_set<int> active_;
};
