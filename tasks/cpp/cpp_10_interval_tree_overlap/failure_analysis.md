# Failure Analysis — cpp_10_interval_tree_overlap

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Breaks equal-timestamp ties by sorting `+1` before `-1`, inflating peak concurrency by 1 whenever one interval ends at the exact instant another starts.

## Why Naive Tests Miss It
- Empty, single, nested overlap, negative timestamp, and invalid-interval checks all pass (`6/8` checks pass).

## Failing Benchmark Checks
- `back_to_back_half_open_no_overlap`
- `paired_touching_peak_2`

## Engineering Fix
Order `-1` (end) before `+1` (start) at equal coordinates (or pop `min_ends.top() <= iv.start` in a min-heap sweep).
