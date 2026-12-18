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
    CHECK_THROWS(RingBuffer(0), std::invalid_argument, "zero_capacity_throws");

    RingBuffer rb(3);
    CHECK(rb.empty() && rb.capacity() == 3, "initial_state");
    CHECK(rb.try_push(10) && rb.try_push(20) && rb.try_push(30), "fill_three");
    CHECK(!rb.try_push(40) && rb.full(), "reject_when_full");
    CHECK(rb.pop() == 10 && rb.size() == 2, "pop_fifo");
    CHECK(rb.try_push(40), "wrap_around_push");
    CHECK(rb.at(0) == 20 && rb.at(1) == 30 && rb.at(2) == 40, "wrap_around_indexing");

    rb.push_overwrite(50);
    rb.push_overwrite(60);
    CHECK(rb.size() == 3 && rb.at(0) == 40 && rb.at(1) == 50 && rb.at(2) == 60, "overwrite_advances_head");
    CHECK(rb.pop() == 40 && rb.pop() == 50 && rb.pop() == 60 && rb.empty(), "drain_after_overwrite");
    CHECK_THROWS(rb.pop(), std::underflow_error, "pop_empty_throws");
    CHECK_THROWS(rb.at(0), std::out_of_range, "at_oob_throws");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
