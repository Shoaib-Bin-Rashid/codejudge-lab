# Task py_10: Out-of-Order Sliding-Window Error-Burst Detector

## Problem Statement
Implement `detect_error_bursts(events: list[tuple[int, str]], window_sec: int, threshold: int) -> list[int]`
where each event is `(timestamp_sec, level)` (e.g. `"ERROR"`, `"INFO"`, `"WARN"`).
Events may arrive **out of timestamp order** and multiple events can share the same timestamp.

## Requirements & Edge Cases
1. Validate `window_sec > 0` and `threshold > 0`, else raise `ValueError`.
2. Consider only `"ERROR"` events (exact case-sensitive match).
3. An **inclusive sliding window** ending at timestamp `t` covers `[t - window_sec + 1, t]`.
4. Return the sorted list of **unique timestamps `t`** (occurring among the `"ERROR"` events) where the count of `"ERROR"` events in `[t - window_sec + 1, t]` is `>= threshold`.
5. Multiple `"ERROR"` events at the exact same timestamp `t` ALL count toward the window ending at `t` (so a burst of `threshold` errors at identical `t` MUST alert at `t`!).
