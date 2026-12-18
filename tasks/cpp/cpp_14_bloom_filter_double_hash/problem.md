# Task `cpp_14_bloom_filter_double_hash`: Binary-Safe Double-Hashed Bloom Filter

## Problem Statement
Implement `BloomFilter` in C++17 using deterministic double hashing over a bit array with strict parameter validation and binary-safe string hashing.

## Functional Requirements
1. `BloomFilter(std::size_t num_bits, std::size_t num_hashes)`
   - Throw `std::invalid_argument` if `num_bits == 0` or `num_hashes == 0`.
2. `void insert(const std::string& key)` and `bool possibly_contains(const std::string& key) const`
   - Must hash **all `key.size()` bytes** (including embedded `'\0'` bytes — never stop at C-string NUL terminators).
   - Must guarantee **zero false negatives** for any inserted key.
   - Use Kirsch-Mitzenmacher double hashing `(h1 + i * h2) % num_bits` with `h2` forced odd (`h2 | 1ULL`) so probe cycles do not collapse.
3. `std::size_t bit_count() const` returns total set bits; `std::size_t size_bits() const` and `std::size_t hash_count() const` return configuration.
4. `void merge(const BloomFilter& other)`
   - Throw `std::invalid_argument` if `other.size_bits() != size_bits()` or `other.hash_count() != hash_count()`.
   - Bitwise-OR `other`'s bitset into `*this`.
5. `void clear()` resets all bits to zero.
