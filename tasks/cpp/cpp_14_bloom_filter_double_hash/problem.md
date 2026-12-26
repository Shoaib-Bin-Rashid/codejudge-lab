# Task `cpp_14_bloom_filter_double_hash`: Binary-Safe Double-Hashed Bloom Filter

## Problem Statement
Implement `class BloomFilter` (header-only, global namespace) in C++17 using deterministic double hashing over a bit array with strict parameter validation and binary-safe string hashing.

## Functional Requirements
1. `BloomFilter(std::size_t num_bits, std::size_t num_hashes)`
   - Throw `std::invalid_argument` if `num_bits == 0` or `num_hashes == 0`.
2. `void insert(const std::string& key)` and `bool possibly_contains(const std::string& key) const`
   - Must hash **all `key.size()` bytes** (including embedded `'\0'` bytes; never stop at C-string NUL terminators).
   - Must guarantee **zero false negatives** for any inserted key.
   - Use Kirsch-Mitzenmacher double hashing `(h1 + i * h2) % num_bits` for `i = 0 .. num_hashes - 1` with `h2` forced odd (`h2 | 1ULL`) so probe cycles do not collapse. `insert` sets exactly these probe bits and nothing else (so `bit_count()` grows by at most `num_hashes` per insert); `possibly_contains` returns `true` iff all of them are set.
   - No specific hash function is mandated: `h1` and `h2` may be any two deterministic, well-mixed 64-bit hashes of the key bytes (for example FNV-1a with two different seeds). They must mix well enough that, in a sparsely populated filter, a key that was not inserted reports `false` even if it differs from an inserted key only in its last byte or only in bytes after an embedded `'\0'`.
   - A filter with no bits set reports `false` for every key.
3. `std::size_t bit_count() const` returns total set bits; `std::size_t size_bits() const` and `std::size_t hash_count() const` return configuration.
4. `void merge(const BloomFilter& other)`
   - Throw `std::invalid_argument` if `other.size_bits() != size_bits()` or `other.hash_count() != hash_count()`.
   - Bitwise-OR `other`'s bitset into `*this`.
5. `void clear()` resets all bits to zero.

## Example
`BloomFilter bf(64, 3)`: `bf.bit_count() == 0`, `bf.possibly_contains("x") == false`; after `bf.insert("x")`: `bf.possibly_contains("x") == true` and `1 <= bf.bit_count() <= 3`; after `bf.clear()`: `bf.bit_count() == 0`. Merging a `BloomFilter(128, 3)` or a `BloomFilter(64, 2)` into `bf` throws `std::invalid_argument`.
