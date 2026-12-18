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
    // 3www7example3com0
    std::vector<uint8_t> pkt = {
        3,'w','w','w', 7,'e','x','a','m','p','l','e', 3,'c','o','m', 0,
        3,'a','p','i', 0xC0, 4  // api.<ptr to example.com>
    };
    CHECK(parse_dns_name(pkt, 0) == "www.example.com", "plain_name");
    CHECK(parse_dns_name(pkt, 17) == "api.example.com", "compressed_pointer");
    CHECK(parse_dns_name(pkt, 16) == "", "root_empty");

    // Self-loop pointer at offset 0 -> 0xC0 0x00
    std::vector<uint8_t> self_loop = {0xC0, 0x00};
    CHECK_THROWS(parse_dns_name(self_loop, 0), std::runtime_error, "self_loop_rejected");

    // 2-node cycle: 0->2, 2->0
    std::vector<uint8_t> cycle = {0xC0, 0x02, 0xC0, 0x00};
    CHECK_THROWS(parse_dns_name(cycle, 0), std::runtime_error, "mutual_cycle_rejected");

    // Reserved bits 0x40
    std::vector<uint8_t> bad_bits = {0x41, 'a', 0};
    CHECK_THROWS(parse_dns_name(bad_bits, 0), std::runtime_error, "reserved_bits_rejected");

    // Missing null terminator
    std::vector<uint8_t> trunc = {3, 'a', 'b', 'c'};
    CHECK_THROWS(parse_dns_name(trunc, 0), std::runtime_error, "missing_terminator_rejected");

    // Exceeds 253 chars (5 labels of 60 chars = 304 chars)
    std::vector<uint8_t> huge;
    for (int i = 0; i < 5; ++i) {
        huge.push_back(60);
        for (int j = 0; j < 60; ++j) huge.push_back('a');
    }
    huge.push_back(0);
    CHECK_THROWS(parse_dns_name(huge, 0), std::runtime_error, "exceeds_253_rejected");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
