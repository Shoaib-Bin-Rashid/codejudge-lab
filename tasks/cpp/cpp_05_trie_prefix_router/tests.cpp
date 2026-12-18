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
    PrefixRouter r;
    r.add_route("/", "root");
    r.add_route("/api", "api_base");
    r.add_route("/api/v1/users", "users_v1");

    CHECK(r.match("/") == "root", "root_match");
    CHECK(r.match("/api") == "api_base", "exact_segment");
    CHECK(r.match("/api/v1/users/42") == "users_v1", "longest_prefix");
    CHECK(r.match("/api/v2/items") == "api_base", "fallback_to_parent");
    CHECK(r.match("/apiv2") == "root", "no_partial_segment_bypass_apiv2");
    CHECK(r.match("/api-admin/delete") == "root", "no_partial_segment_bypass_hyphen");

    PrefixRouter no_root;
    no_root.add_route("/admin", "admin_panel");
    CHECK(no_root.match("/admin-public") == "", "unmatched_sibling_returns_empty");
    CHECK(no_root.match("/admin/") == "admin_panel", "trailing_slash_normalized");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
