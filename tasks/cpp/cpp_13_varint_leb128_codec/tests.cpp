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

#include <limits>

int main() {
    auto e0 = encode_uleb128(0);
    CHECK(e0.size() == 1 && e0[0] == 0 && decode_uleb128(e0).first == 0, "zero_roundtrip");

    auto e624485 = encode_uleb128(624485);
    CHECK(e624485 == (std::vector<uint8_t>{0xE5, 0x8E, 0x26}), "rfc_example_encode");
    auto d1 = decode_uleb128(e624485);
    CHECK(d1.first == 624485 && d1.second == 3, "rfc_example_decode");

    uint64_t maxv = std::numeric_limits<uint64_t>::max();
    auto emax = encode_uleb128(maxv);
    CHECK(emax.size() == 10 && decode_uleb128(emax).first == maxv, "uint64_max_10_bytes");

    // 10th byte = 0x02 overflows 64 bits (represents 2^64 + ...)
    std::vector<uint8_t> ovf10 = {0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x02};
    CHECK_THROWS(decode_uleb128(ovf10), std::overflow_error, "tenth_byte_overflow_throws");

    // 11-byte stream overflows
    std::vector<uint8_t> ovf11 = {0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x80, 0x81, 0x01};
    CHECK_THROWS(decode_uleb128(ovf11), std::overflow_error, "eleven_byte_overflow_throws");

    CHECK_THROWS(decode_uleb128({0x80, 0x80}), std::runtime_error, "truncated_throws");
    CHECK_THROWS(decode_uleb128({}), std::runtime_error, "empty_throws");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
