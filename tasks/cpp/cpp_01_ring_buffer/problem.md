# Task cpp_01: Fixed-Capacity Circular Ring Buffer (C++17)

## Problem Statement
Implement `class RingBuffer` storing `int` values with fixed `size_t capacity`:
- Constructor throws `std::invalid_argument` if `capacity == 0`.
- `bool try_push(int v)`: appends `v` if not full (returns `true`), else leaves buffer unchanged (`false`).
- `void push_overwrite(int v)`: appends `v`; if full, overwrites the **oldest** element and advances `head`.
- `int pop()`: removes and returns oldest element; throws `std::underflow_error` if empty.
- `int at(size_t index) const`: returns logical element at `0 <= index < size()` (0 = oldest); throws `std::out_of_range` otherwise.
- `size_t size() const`, `size_t capacity() const`, `bool empty() const`, `bool full() const`.
