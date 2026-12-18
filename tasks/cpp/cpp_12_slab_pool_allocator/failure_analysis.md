# Failure Analysis — cpp_12_slab_pool_allocator

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Pushes any in-range `slot` directly onto `free_list_` without tracking allocation state, allowing double-free to inflate `available()` past capacity and hand the same slot simultaneously to two callers.

## Why Naive Tests Miss It
- Normal alloc/exhaust/dealloc/oob tests all pass (`6/9` checks pass).

## Failing Benchmark Checks
- `double_free_detected`
- `double_free_did_not_inflate_free_list`
- `slot_reused_cleanly`

## Engineering Fix
Maintain an `in_use_` bitmap (or active set) and reject `deallocate(slot)` with `std::logic_error` whenever `!in_use_[slot]`.
