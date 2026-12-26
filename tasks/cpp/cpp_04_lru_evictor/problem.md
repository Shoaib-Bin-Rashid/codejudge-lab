# Task cpp_04: O(1) LRU Cache with Non-Refreshing Peek (C++17)

## Problem Statement
Implement `class LruCache` (header-only, global namespace) mapping `std::string -> int`:
- Constructor `explicit LruCache(size_t capacity)` throws `std::invalid_argument` if `capacity == 0`.
- `void put(const std::string& k, int v)`: inserts or updates `k` as MRU. Updating an existing key replaces its value and never evicts; inserting a new key when `size() == capacity` first evicts the least recently used key.
- `std::optional<int> get(const std::string& k)`: returns value and marks `k` as MRU, else `std::nullopt`.
- `std::optional<int> peek(const std::string& k) const`: returns value WITHOUT changing recency order (`std::nullopt` if absent).
- `bool erase(const std::string& k)`: removes key if present and returns `true`, else `false`. The freed slot is reusable: a later insert does not evict while `size() < capacity`.
- `size_t size() const`: number of keys currently stored.

## Example
With `LruCache c(2)`: `put("a",1)`, `put("b",2)`, `peek("a")` -> `1`, `put("c",3)` evicts `"a"` (peek did not refresh it), so `get("a")` -> `std::nullopt` and `get("b")` -> `2`. Then `put("c",30)` only updates `"c"` (now MRU, `"b"` is LRU), and `put("d",4)` evicts `"b"`.
