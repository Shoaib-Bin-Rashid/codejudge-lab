# Task cpp_12: Fixed-Block Slab Allocator with Double-Free & Bounds Guard (C++17)

## Problem Statement
Implement `class SlabPool` (header-only, global namespace):
- `explicit SlabPool(size_t capacity)`: allocates `capacity` integer slot IDs `0..capacity-1` (`capacity == 0` throws `std::invalid_argument`).
- `int allocate()`: returns a currently free slot index in `[0, capacity)` and marks it used (two live allocations never share an index; a deallocated index may be handed out again), or throws `std::bad_alloc` if exhausted.
- `void deallocate(int slot)`:
  - Throws `std::out_of_range` if `slot < 0 || slot >= capacity`.
  - **Double-Free Guard:** Throws `std::logic_error` if `slot` is in range but ALREADY free, including never allocated (MUST NOT push duplicate slot into free list!). A failed `deallocate` leaves `available()` and `used()` unchanged.
- `size_t available() const` (number of free slots), `size_t used() const` (number of allocated slots); `available() + used() == capacity` always.

## Example
With `SlabPool p(1)`: `allocate()` -> `0` (`used() == 1`, `available() == 0`); `allocate()` throws `std::bad_alloc`; `deallocate(0)` succeeds; `deallocate(0)` again throws `std::logic_error` and `available()` stays `1`; `deallocate(1)` and `deallocate(-1)` throw `std::out_of_range`; `allocate()` -> `0`.
