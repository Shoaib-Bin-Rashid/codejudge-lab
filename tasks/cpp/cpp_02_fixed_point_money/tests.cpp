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

#include <cstdint>
#include <limits>

int main() {
    constexpr int64_t MAX = std::numeric_limits<int64_t>::max();
    constexpr int64_t MIN = std::numeric_limits<int64_t>::min();

    CHECK(money::safe_add(100, -40) == 60, "add_normal");
    CHECK_THROWS(money::safe_add(MAX, 1), std::overflow_error, "add_pos_overflow");
    CHECK_THROWS(money::safe_add(MIN, -1), std::overflow_error, "add_neg_underflow");

    CHECK(money::safe_mul(-12, 5) == -60, "mul_normal");
    CHECK_THROWS(money::safe_mul(MAX, 2), std::overflow_error, "mul_overflow");
    CHECK_THROWS(money::safe_mul(MIN, -1), std::overflow_error, "mul_int64_min_neg1");

    // Banker's rounding (half-to-even)
    CHECK(money::div_half_even(5, 2) == 2, "half_to_even_2_5");
    CHECK(money::div_half_even(7, 2) == 4, "half_to_even_3_5");
    CHECK(money::div_half_even(-5, 2) == -2, "half_to_even_neg_2_5");
    CHECK(money::div_half_even(-7, 2) == -4, "half_to_even_neg_3_5");

    // Precision beyond 53-bit IEEE-754 double!
    int64_t big = (1LL << 56) + 3;
    CHECK(money::div_half_even(big, 1) == big, "exact_64bit_no_double_loss");
    CHECK_THROWS(money::div_half_even(10, 0), std::invalid_argument, "div_zero");
    CHECK_THROWS(money::div_half_even(MIN, -1), std::overflow_error, "div_min_neg1");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
