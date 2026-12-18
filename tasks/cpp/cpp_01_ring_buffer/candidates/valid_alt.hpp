#pragma once
#include <cstddef>
#include <deque>
#include <stdexcept>

class RingBuffer {
public:
    explicit RingBuffer(std::size_t cap) : cap_(cap) {
        if (cap == 0) throw std::invalid_argument("capacity must be > 0");
    }

    bool try_push(int v) {
        if (q_.size() >= cap_) return false;
        q_.push_back(v);
        return true;
    }

    void push_overwrite(int v) {
        if (q_.size() >= cap_) q_.pop_front();
        q_.push_back(v);
    }

    int pop() {
        if (q_.empty()) throw std::underflow_error("empty");
        int v = q_.front();
        q_.pop_front();
        return v;
    }

    int at(std::size_t index) const {
        if (index >= q_.size()) throw std::out_of_range("oob");
        return q_[index];
    }

    std::size_t size() const { return q_.size(); }
    std::size_t capacity() const { return cap_; }
    bool empty() const { return q_.empty(); }
    bool full() const { return q_.size() == cap_; }

private:
    std::size_t cap_;
    std::deque<int> q_;
};
