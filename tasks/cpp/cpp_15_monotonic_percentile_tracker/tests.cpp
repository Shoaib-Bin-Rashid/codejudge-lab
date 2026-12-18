#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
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
    MonotonicLatencyTracker empty;
    CHECK_THROWS(empty.percentile(50), std::runtime_error, "empty_percentile_throws");
    CHECK_THROWS(empty.mean(), std::runtime_error, "empty_mean_throws");

    MonotonicLatencyTracker tr;
    tr.record(100, 10);
    tr.record(100, 20);  // equal timestamp allowed
    tr.record(200, 30);
    tr.record(300, 40);
    tr.record(400, 50);
    CHECK(tr.count() == 5, "count_after_five_records");
    CHECK(std::fabs(tr.mean() - 30.0) < 1e-6, "basic_mean");
    CHECK(tr.percentile(100) == 50, "p100_max");

    CHECK_THROWS(tr.record(399, 15), std::invalid_argument, "reject_backward_timestamp");
    CHECK(tr.count() == 5, "backward_timestamp_does_not_mutate");
    CHECK_THROWS(tr.percentile(0), std::invalid_argument, "reject_p0");
    CHECK_THROWS(tr.percentile(101), std::invalid_argument, "reject_p101");

    // Invariant 1: exact nearest-rank on 5 elements [10,20,30,40,50]:
    // p50 -> ceil(2.5)=3 -> 30; p60 -> ceil(3.0)=3 -> 30 (floor gives idx 3 -> 40!)
    CHECK(tr.percentile(50) == 30 && tr.percentile(60) == 30 && tr.percentile(20) == 10, "exact_nearest_rank");

    // Invariant 2: uint64_t sum overflow guard (3 * 10^19 > UINT64_MAX ~ 1.844e19)
    MonotonicLatencyTracker big;
    const std::uint64_t huge = 10000000000000000000ULL;  // 1e19
    big.record(1, huge);
    big.record(2, huge);
    big.record(3, huge);
    const double rel_err = std::fabs(big.mean() - static_cast<double>(huge)) / static_cast<double>(huge);
    CHECK(rel_err < 1e-9, "overflow_safe_large_mean");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
