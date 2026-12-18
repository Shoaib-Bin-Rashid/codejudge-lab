#pragma once

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <vector>

class BloomFilter {
public:
    BloomFilter(std::size_t num_bits, std::size_t num_hashes)
        : num_bits_(num_bits), num_hashes_(num_hashes), bits_((num_bits + 63) / 64, 0ULL) {
        if (num_bits == 0 || num_hashes == 0) {
            throw std::invalid_argument("num_bits and num_hashes must be > 0");
        }
    }

    void insert(const std::string& key) {
        const std::uint64_t h1 = fnv1a_cstr(key.c_str(), 14695981039346656037ULL);
        const std::uint64_t h2 = fnv1a_cstr(key.c_str(), 1099511628211ULL) | 1ULL;
        for (std::size_t i = 0; i < num_hashes_; ++i) {
            const std::size_t pos = static_cast<std::size_t>((h1 + static_cast<std::uint64_t>(i) * h2) % num_bits_);
            bits_[pos >> 6] |= (1ULL << (pos & 63U));
        }
    }

    bool possibly_contains(const std::string& key) const {
        const std::uint64_t h1 = fnv1a_cstr(key.c_str(), 14695981039346656037ULL);
        const std::uint64_t h2 = fnv1a_cstr(key.c_str(), 1099511628211ULL) | 1ULL;
        for (std::size_t i = 0; i < num_hashes_; ++i) {
            const std::size_t pos = static_cast<std::size_t>((h1 + static_cast<std::uint64_t>(i) * h2) % num_bits_);
            if ((bits_[pos >> 6] & (1ULL << (pos & 63U))) == 0ULL) {
                return false;
            }
        }
        return true;
    }

    void merge(const BloomFilter& other) {
        // BUG 2: silently ignores mismatched num_bits/num_hashes and truncates loop to min size
        const std::size_t n = std::min(bits_.size(), other.bits_.size());
        for (std::size_t i = 0; i < n; ++i) {
            bits_[i] |= other.bits_[i];
        }
    }

    void clear() {
        std::fill(bits_.begin(), bits_.end(), 0ULL);
    }

    std::size_t bit_count() const {
        std::size_t total = 0;
        for (std::uint64_t word : bits_) {
            total += static_cast<std::size_t>(__builtin_popcountll(word));
        }
        return total;
    }

    std::size_t size_bits() const { return num_bits_; }
    std::size_t hash_count() const { return num_hashes_; }

private:
    // BUG 1: uses NUL-terminated C-string traversal, truncating binary keys containing '\0'
    static std::uint64_t fnv1a_cstr(const char* s, std::uint64_t seed) {
        std::uint64_t h = seed;
        for (const unsigned char* p = reinterpret_cast<const unsigned char*>(s); *p != 0; ++p) {
            h ^= static_cast<std::uint64_t>(*p);
            h *= 1099511628211ULL;
        }
        return h;
    }

    std::size_t num_bits_;
    std::size_t num_hashes_;
    std::vector<std::uint64_t> bits_;
};
