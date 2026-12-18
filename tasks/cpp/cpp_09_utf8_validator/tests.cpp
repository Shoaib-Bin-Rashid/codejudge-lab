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
    CHECK(is_valid_utf8({}), "empty_ok");
    CHECK(is_valid_utf8({'H', 'i', '!'}), "ascii_ok");
    CHECK(is_valid_utf8({0xC3, 0xA9, 0xE2, 0x82, 0xAC, 0xF0, 0x9F, 0x98, 0x80}), "valid_2_3_4_byte");
    CHECK(!is_valid_utf8({0xE2, 0x82}), "truncated_3byte_rejected");
    CHECK(!is_valid_utf8({0xC0, 0xAF}), "overlong_slash_rejected");
    CHECK(!is_valid_utf8({0xE0, 0x80, 0xAF}), "overlong_3byte_rejected");
    CHECK(!is_valid_utf8({0xED, 0xA0, 0x80}), "utf16_surrogate_rejected");
    CHECK(!is_valid_utf8({0xF4, 0x90, 0x80, 0x80}), "above_u10ffff_rejected");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
