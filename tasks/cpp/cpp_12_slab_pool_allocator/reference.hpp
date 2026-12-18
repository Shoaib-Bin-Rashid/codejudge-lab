#pragma once
#include <cstddef>
#include <new>
#include <stdexcept>
#include <vector>

class SlabPool {
public:
    explicit SlabPool(std::size_t capacity) : cap_(capacity), in_use_(capacity, false) {
        if (capacity == 0) throw std::invalid_argument("capacity must be > 0");
        free_list_.reserve(capacity);
        for (std::size_t i = capacity; i > 0; --i) {
            free_list_.push_back(static_cast<int>(i - 1));
        }
    }

    int allocate() {
        if (free_list_.empty()) throw std::bad_alloc();
        int slot = free_list_.back();
        free_list_.pop_back();
        in_use_[static_cast<std::size_t>(slot)] = true;
        return slot;
    }

    void deallocate(int slot) {
        if (slot < 0 || static_cast<std::size_t>(slot) >= cap_) {
            throw std::out_of_range("slot out of pool bounds");
        }
        if (!in_use_[static_cast<std::size_t>(slot)]) {
            throw std::logic_error("double free detected");
        }
        in_use_[static_cast<std::size_t>(slot)] = false;
        free_list_.push_back(slot);
    }

    std::size_t available() const { return free_list_.size(); }
    std::size_t used() const { return cap_ - free_list_.size(); }

private:
    std::size_t cap_;
    std::vector<bool> in_use_;
    std::vector<int> free_list_;
};
