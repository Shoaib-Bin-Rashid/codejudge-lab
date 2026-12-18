# Failure Analysis — cpp_06_rate_window_counter

`flawed_subtle.hpp` computes `uint64_t cutoff = ts_ms - window_ + 1`. Whenever `ts_ms < window_ms` (e.g., monotonic uptime right after boot), unsigned wrap-around yields `cutoff ~ 1.84e19`, causing the pruning loop to discard every valid event.
