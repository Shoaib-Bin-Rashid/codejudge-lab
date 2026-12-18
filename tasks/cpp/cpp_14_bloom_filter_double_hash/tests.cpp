#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include CODEJUDGE_HEADER

static int g_passed = 0;
static int g_failed = 0;

#define CHECK(cond, name) do { \
    if (cond) { ++g_passed; } \
    else { ++g_failed; std::cerr << "FAIL: " << (name) << std::endl; } \
} while (0)

#define CHECK_THROWS(expr, ex_type, name) do { \
    bool caught = false; \
    try { (void)(expr); } catch (const ex_type&) { caught = true; } catch (...) {} \
    if (caught) { ++g_passed; } \
    else { ++g_failed; std::cerr << "FAIL(no-throw): " << (name) << std::endl; } \
} while (0)

int main() {
    CHECK_THROWS((BloomFilter(0, 3)), std::invalid_argument, "reject_zero_bits");
    CHECK_THROWS((BloomFilter(128, 0)), std::invalid_argument, "reject_zero_hashes");

    BloomFilter bf(1024, 4);
    CHECK(bf.bit_count() == 0 && !bf.possibly_contains("alpha"), "empty_filter");

    bf.insert("alpha");
    bf.insert("beta");
    CHECK(bf.possibly_contains("alpha") && bf.possibly_contains("beta"), "basic_membership");
    CHECK(bf.bit_count() >= 2 && bf.bit_count() <= 8, "bit_count_reasonable");

    BloomFilter bf2(1024, 4);
    bf2.insert("gamma");
    bf.merge(bf2);
    CHECK(bf.possibly_contains("alpha") && bf.possibly_contains("gamma"), "valid_merge");

    bf.clear();
    CHECK(bf.bit_count() == 0 && !bf.possibly_contains("alpha"), "clear_resets_bits");

    // Invariant 1: binary keys with embedded NUL bytes must NOT collide trivially
    BloomFilter bin(4096, 5);
    std::string k1("prefix\0secret_a", 15);
    std::string k2("prefix\0secret_b", 15);
    bin.insert(k1);
    CHECK(bin.possibly_contains(k1) && !bin.possibly_contains(k2), "binary_embedded_nul_distinct");

    // Invariant 2: merging mismatched dimensions or hash counts must throw
    BloomFilter other_bits(2048, 5);
    BloomFilter other_hashes(4096, 3);
    bool threw_bits = false;
    try { bin.merge(other_bits); } catch (const std::invalid_argument&) { threw_bits = true; }
    bool threw_hashes = false;
    try { bin.merge(other_hashes); } catch (const std::invalid_argument&) { threw_hashes = true; }
    CHECK(threw_bits && threw_hashes, "reject_mismatched_merge");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
