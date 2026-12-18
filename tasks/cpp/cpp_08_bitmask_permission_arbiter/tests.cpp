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
    constexpr uint32_t READ = 1u << 0;
    constexpr uint32_t WRITE = 1u << 1;
    constexpr uint32_t DELETE = 1u << 2;
    constexpr uint32_t ADMIN = 1u << 3;

    std::vector<Rule> r1 = {{true, READ | WRITE}, {false, WRITE}};
    CHECK(resolve_permissions(r1, 0xFF) == READ, "deny_after_allow");

    // Critical: DENY appears BEFORE ALLOW -> DENY MUST STILL WIN!
    std::vector<Rule> r2 = {{false, DELETE}, {true, READ | WRITE | DELETE}};
    CHECK(resolve_permissions(r2, 0xFF) == (READ | WRITE), "deny_before_allow_still_dominates");

    // Tenant ceiling caps privilege escalation
    std::vector<Rule> r3 = {{true, READ | WRITE | ADMIN}};
    CHECK(resolve_permissions(r3, READ | WRITE) == (READ | WRITE), "tenant_ceiling_enforced");

    // Empty rules grant nothing
    CHECK(resolve_permissions({}, 0xFF) == 0, "default_deny_empty");

    // has_all checks ALL bits, not ANY bit
    CHECK(has_all(READ | WRITE, READ | WRITE), "has_all_exact");
    CHECK(!has_all(READ, READ | WRITE), "has_all_rejects_partial_overlap");
    CHECK(has_all(0, 0), "has_all_empty_required");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
