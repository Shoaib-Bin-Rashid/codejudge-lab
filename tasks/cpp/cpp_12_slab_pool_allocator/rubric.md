# Grading Rubric — cpp_12_slab_pool_allocator (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Double-free detection & list integrity | 45 | Throws `std::logic_error` on double free without corrupting `available()` or handing out duplicate slots |
| Allocation & reuse correctness | 30 | Returns distinct slots, throws `std::bad_alloc` when full, reuses freed slots cleanly |
| Bounds & constructor validation | 25 | Rejects `capacity == 0` and out-of-range slot IDs |
