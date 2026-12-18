#pragma once
#include <cstddef>
#include <new>
#include <stdexcept>
#include <vector>

class SlabPool {
public:
    explicit SlabPool(std::size_t cap) : cap_(cap) {
        if (cap == 0) throw std::invalid_argument("cap==0");
        for (std::size_t i = 0; i < cap; ++i) free_list_.push_back(static_cast<int>(i));
    }

    int allocate() {
        if (free_list_.empty()) throw std::bad_alloc();
        int s = free_list_.back();
        free_list_.pop_back();
        return s;
    }

    void deallocate(int slot) {
        if (slot < 0 || static_cast<std::size_t>(slot) >= cap_) throw std::out_of_range("oob");
        // Classic memory allocator CVE: pushes slot onto free_list_ WITHOUT checking if already free!
        // Causes double-free corruption and hands the same slot out twice simultaneously!
        free_list_.push_back(slot);
    }

    std::size_t available() const { return free_list_.size(); }
    std::size_t used() const { return cap_ - free_list_.size(); }

private:
    std::size_t cap_;
    std::vector<int> free_list_;
};
