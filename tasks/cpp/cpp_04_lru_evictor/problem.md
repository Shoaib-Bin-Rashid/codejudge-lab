# Task cpp_04: O(1) LRU Cache with Non-Refreshing Peek (C++17)

## Problem Statement
Implement `class LruCache` mapping `std::string -> int`:
- Constructor `explicit LruCache(size_t capacity)` throws `std::invalid_argument` if `capacity == 0`.
- `void put(const std::string& k, int v)`: inserts or updates `k` as MRU; evicts LRU if full.
- `std::optional<int> get(const std::string& k)`: returns value and marks MRU, else `std::nullopt`.
- `std::optional<int> peek(const std::string& k) const`: returns value WITHOUT changing recency order.
- `bool erase(const std::string& k)`: removes key if present and returns `true`, else `false`.
- `size_t size() const`.
