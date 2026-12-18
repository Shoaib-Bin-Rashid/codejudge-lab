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
    CHECK_THROWS(SlabPool(0), std::invalid_argument, "zero_cap_throws");
    SlabPool p(2);
    int s1 = p.allocate();
    int s2 = p.allocate();
    CHECK(s1 != s2 && p.used() == 2 && p.available() == 0, "alloc_two_distinct");
    CHECK_THROWS(p.allocate(), std::bad_alloc, "exhausted_throws");

    p.deallocate(s1);
    CHECK(p.used() == 1 && p.available() == 1, "dealloc_once_ok");
    CHECK_THROWS(p.deallocate(s1), std::logic_error, "double_free_detected");
    CHECK(p.available() == 1, "double_free_did_not_inflate_free_list");

    int s3 = p.allocate();
    CHECK(s3 == s1 && p.available() == 0, "slot_reused_cleanly");
    CHECK_THROWS(p.deallocate(-1), std::out_of_range, "neg_slot_oob");
    CHECK_THROWS(p.deallocate(2), std::out_of_range, "hi_slot_oob");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
