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
    CHECK(max_concurrent_overlap({}) == 0, "empty_zero");
    CHECK(max_concurrent_overlap({{1, 5}}) == 1, "single_one");
    CHECK(max_concurrent_overlap({{0, 10}, {10, 20}, {20, 30}}) == 1, "back_to_back_half_open_no_overlap");
    CHECK(max_concurrent_overlap({{0, 10}, {5, 15}, {8, 12}}) == 3, "triple_overlap");
    CHECK(max_concurrent_overlap({{0, 10}, {0, 10}, {10, 20}, {10, 20}}) == 2, "paired_touching_peak_2");
    CHECK(max_concurrent_overlap({{-100, -50}, {-75, -25}}) == 2, "negative_timestamps");
    CHECK_THROWS(max_concurrent_overlap({{5, 5}}), std::invalid_argument, "zero_width_rejected");
    CHECK_THROWS(max_concurrent_overlap({{10, 5}}), std::invalid_argument, "inverted_rejected");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
