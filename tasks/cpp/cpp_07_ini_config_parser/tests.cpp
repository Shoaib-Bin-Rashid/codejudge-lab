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
    std::string cfg =
        "global_key = 1\n"
        "[db]\n"
        "host = localhost # inline comment\n"
        "password = \"p@ss#word;123\" ; real secret with hash\n"
        "padded = \"  keep spaces  \"\n"
        "escaped = \"say \\\"hi\\\"\"\n";

    auto m = parse_ini(cfg);
    CHECK(m[""]["global_key"] == "1", "global_section");
    CHECK(m["db"]["host"] == "localhost", "unquoted_inline_comment_stripped");
    CHECK(m["db"]["password"] == "p@ss#word;123", "quoted_hash_and_semicolon_preserved");
    CHECK(m["db"]["padded"] == "  keep spaces  ", "quoted_whitespace_preserved");
    CHECK(m["db"]["escaped"] == "say \"hi\"", "escaped_quote_handled");

    CHECK_THROWS(parse_ini("[unclosed\na=1"), std::runtime_error, "unclosed_section_throws");
    CHECK_THROWS(parse_ini("a = \"unclosed"), std::runtime_error, "unclosed_quote_throws");
    CHECK_THROWS(parse_ini("a = \"ok\" garbage"), std::runtime_error, "trailing_garbage_throws");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
