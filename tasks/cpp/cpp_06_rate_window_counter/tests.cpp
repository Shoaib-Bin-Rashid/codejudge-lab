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
    CHECK_THROWS(SlidingCounter(0), std::invalid_argument, "zero_window");

    // Critical underflow test: timestamps < window_ms (fresh boot / monotonic clock near 0)
    SlidingCounter sc(1000);
    sc.record(0);
    sc.record(5);
    sc.record(10);
    CHECK(sc.count(10) == 3, "no_uint64_underflow_near_zero");
    CHECK(sc.count(999) == 3, "exact_boundary_included");
    CHECK(sc.count(1000) == 2, "event_at_0_expired_at_1000");
    CHECK(sc.count(1005) == 1, "event_at_5_expired_at_1005");
    CHECK(sc.count(1010) == 0, "all_expired");

    SlidingCounter sc2(50);
    sc2.record(5000);
    sc2.record(5049);
    CHECK(sc2.count(5049) == 2, "normal_large_ts");
    CHECK(sc2.count(5050) == 1, "normal_expiry");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
