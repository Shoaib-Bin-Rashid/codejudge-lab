#pragma once
#include <cstddef>
#include <stdexcept>
#include <vector>

class RingBuffer {
public:
    explicit RingBuffer(std::size_t cap) : buf_(cap), cap_(cap) {
        if (cap == 0) throw std::invalid_argument("cap==0");
    }

    bool try_push(int v) {
        if (count_ == cap_) return false;
        buf_[tail_] = v;
        tail_ = (tail_ + 1) % cap_;
        ++count_;
        return true;
    }

    void push_overwrite(int v) {
        // Subtle bug 1: writes to tail_ and advances tail_, but forgets to advance head_ when full!
        buf_[tail_] = v;
        tail_ = (tail_ + 1) % cap_;
        if (count_ < cap_) ++count_;
    }

    int pop() {
        if (count_ == 0) throw std::underflow_error("empty");
        int v = buf_[head_];
        head_ = (head_ + 1) % cap_;
        --count_;
        return v;
    }

    int at(std::size_t index) const {
        if (index >= count_) throw std::out_of_range("oob");
        // Subtle bug 2: forgets `% cap_` wrap-around on `head_ + index`!
        return buf_[(head_ + index) < cap_ ? (head_ + index) : 0];
    }

    std::size_t size() const { return count_; }
    std::size_t capacity() const { return cap_; }
    bool empty() const { return count_ == 0; }
    bool full() const { return count_ == cap_; }

private:
    std::vector<int> buf_;
    std::size_t cap_;
    std::size_t head_ = 0;
    std::size_t tail_ = 0;
    std::size_t count_ = 0;
};
