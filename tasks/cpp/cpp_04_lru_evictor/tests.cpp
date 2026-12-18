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
    CHECK_THROWS(LruCache(0), std::invalid_argument, "zero_cap_throws");
    LruCache c(2);
    c.put("a", 1);
    c.put("b", 2);
    CHECK(c.peek("a").value_or(-1) == 1, "peek_returns_val");
    // peek did NOT refresh 'a', so inserting 'c' evicts 'a'
    c.put("c", 3);
    CHECK(!c.get("a").has_value() && c.get("b").value_or(-1) == 2, "peek_did_not_promote");

    // Updating existing key 'c' MUST promote it to MRU (making 'b' LRU)
    c.put("c", 30);
    c.put("d", 4);
    CHECK(!c.get("b").has_value() && c.get("c").value_or(-1) == 30, "update_promotes_mru");

    // Erase frees slot so next insert does NOT evict live key
    CHECK(c.erase("c") && !c.erase("missing") && c.size() == 1, "erase_works");
    c.put("e", 5);
    CHECK(c.size() == 2 && c.get("d").value_or(-1) == 4 && c.get("e").value_or(-1) == 5, "erase_reclaims_capacity");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
