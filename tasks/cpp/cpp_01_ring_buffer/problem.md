# Task cpp_01: Fixed-Capacity Circular Ring Buffer (C++17)

## Problem Statement
Implement `class RingBuffer` (header-only, global namespace) storing `int` values with fixed `size_t capacity`:
- Constructor `explicit RingBuffer(size_t capacity)` throws `std::invalid_argument` if `capacity == 0`.
- `bool try_push(int v)`: appends `v` if not full (returns `true`), else leaves buffer unchanged (`false`).
- `void push_overwrite(int v)`: appends `v`; if full, overwrites the **oldest** element and advances `head` (size stays equal to capacity; the element after the overwritten one becomes the oldest).
- `int pop()`: removes and returns oldest element; throws `std::underflow_error` if empty.
- `int at(size_t index) const`: returns logical element at `0 <= index < size()` (0 = oldest); throws `std::out_of_range` otherwise.
- `size_t size() const`, `size_t capacity() const`, `bool empty() const`, `bool full() const`.

## Example
With `RingBuffer rb(2)`: `try_push(1)` -> `true`, `try_push(2)` -> `true`, `try_push(3)` -> `false` (contents stay `[1, 2]`); `push_overwrite(3)` -> contents `[2, 3]`, `size() == 2`; `pop()` -> `2`; `at(0)` -> `3`; `at(1)` throws `std::out_of_range`.
