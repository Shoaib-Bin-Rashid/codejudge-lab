# Task cpp_12: Fixed-Block Slab Allocator with Double-Free & Bounds Guard (C++17)

## Problem Statement
Implement `class SlabPool`:
- `explicit SlabPool(size_t capacity)`: allocates `capacity` integer slot IDs `0..capacity-1` (`capacity == 0` throws `std::invalid_argument`).
- `int allocate()`: returns a free slot index in `[0, capacity)`, or throws `std::bad_alloc` if exhausted.
- `void deallocate(int slot)`:
  - Throws `std::out_of_range` if `slot < 0 || slot >= capacity`.
  - **Double-Free Guard:** Throws `std::logic_error` if `slot` is ALREADY free (MUST NOT push duplicate slot into free list!).
- `size_t available() const`, `size_t used() const`.
