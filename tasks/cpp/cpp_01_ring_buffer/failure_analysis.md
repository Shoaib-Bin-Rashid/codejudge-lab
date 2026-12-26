# Failure Analysis — cpp_01_ring_buffer

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
1. `push_overwrite()` writes into `buf_[tail_]` and advances `tail_`, but forgets to advance `head_` when `count_ == cap_`, leaving `head_` pointing at the newly overwritten value rather than the true second-oldest element.
2. `at(index)` clamps wrapped indices `(head_ + index) >= cap_` to `0` instead of computing `(head_ + index) % cap_`.

## Why Naive Tests Miss It
- Basic push, pop, full-rejection, and empty-throw checks all pass (`7/11` checks pass).
- The bug only surfaces after wrap-around combined with multiple overwrites.

## Failing Benchmark Tests
- `overwrite_advances_head`
- `drain_after_overwrite`
- `pop_empty_throws`
- `at_oob_throws`

## Engineering Fix
Compute write slots from `(head_ + count_) % cap_` (or advance `head_ = (head_ + 1) % cap_` whenever overwriting at capacity) and index logically via `buf_[(head_ + index) % cap_]`.
