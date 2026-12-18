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
        : num_bits_(num_bits), num_hashes_(num_hashes), bits_(num_bits, 0U) {
        if (num_bits == 0 || num_hashes == 0) {
            throw std::invalid_argument("BloomFilter dimensions must be positive");
        }
    }

    void insert(const std::string& key) {
        const auto [h1, h2] = dual_hash(key);
        for (std::size_t i = 0; i < num_hashes_; ++i) {
            bits_[static_cast<std::size_t>((h1 + i * h2) % num_bits_)] = 1U;
        }
    }

    bool possibly_contains(const std::string& key) const {
        const auto [h1, h2] = dual_hash(key);
        for (std::size_t i = 0; i < num_hashes_; ++i) {
            if (bits_[static_cast<std::size_t>((h1 + i * h2) % num_bits_)] == 0U) {
                return false;
            }
        }
        return true;
    }

    void merge(const BloomFilter& other) {
        if (other.num_bits_ != num_bits_ || other.num_hashes_ != num_hashes_) {
            throw std::invalid_argument("Mismatched BloomFilter dimensions");
        }
        for (std::size_t i = 0; i < num_bits_; ++i) {
            bits_[i] = static_cast<std::uint8_t>(bits_[i] | other.bits_[i]);
        }
    }

    void clear() {
        std::fill(bits_.begin(), bits_.end(), 0U);
    }

    std::size_t bit_count() const {
        std::size_t cnt = 0;
        for (std::uint8_t b : bits_) {
            cnt += b;
        }
        return cnt;
    }

    std::size_t size_bits() const { return num_bits_; }
    std::size_t hash_count() const { return num_hashes_; }

private:
    static std::pair<std::uint64_t, std::uint64_t> dual_hash(const std::string& key) {
        std::uint64_t h1 = 0xcbf29ce484222325ULL;
        std::uint64_t h2 = 0x9e3779b97f4a7c15ULL;
        for (unsigned char c : key) {
            h1 = (h1 ^ c) * 0x100000001b3ULL;
            h2 = ((h2 << 5) ^ (h2 >> 27) ^ c) * 0xbf58476d1ce4e5b9ULL;
        }
        return {h1, h2 | 1ULL};
    }

    std::size_t num_bits_;
    std::size_t num_hashes_;
    std::vector<std::uint8_t> bits_;
};
