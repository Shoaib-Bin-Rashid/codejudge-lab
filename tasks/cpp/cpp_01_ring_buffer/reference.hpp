#pragma once
#include <cstddef>
#include <stdexcept>
#include <vector>

class RingBuffer {
public:
    explicit RingBuffer(std::size_t cap) : buf_(cap), cap_(cap) {
        if (cap == 0) throw std::invalid_argument("capacity must be > 0");
    }

    bool try_push(int v) {
        if (count_ == cap_) return false;
        buf_[(head_ + count_) % cap_] = v;
        ++count_;
        return true;
    }

    void push_overwrite(int v) {
        if (count_ == cap_) {
            buf_[head_] = v;
            head_ = (head_ + 1) % cap_;
        } else {
            buf_[(head_ + count_) % cap_] = v;
            ++count_;
        }
    }

    int pop() {
        if (count_ == 0) throw std::underflow_error("empty ring buffer");
        int v = buf_[head_];
        head_ = (head_ + 1) % cap_;
        --count_;
        return v;
    }

    int at(std::size_t index) const {
        if (index >= count_) throw std::out_of_range("index out of range");
        return buf_[(head_ + index) % cap_];
    }

    std::size_t size() const { return count_; }
    std::size_t capacity() const { return cap_; }
    bool empty() const { return count_ == 0; }
    bool full() const { return count_ == cap_; }

private:
    std::vector<int> buf_;
    std::size_t cap_;
    std::size_t head_ = 0;
    std::size_t count_ = 0;
};
