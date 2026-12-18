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
    CHECK(b64url_encode({}) == "" && b64url_decode("").empty(), "empty_roundtrip");
    std::vector<uint8_t> raw = {0xFB, 0xFF, 0xFE, 0x01};
    std::string enc = b64url_encode(raw);
    CHECK(enc.find('+') == std::string::npos && enc.find('/') == std::string::npos && enc.find('=') == std::string::npos, "url_safe_no_pad");
    CHECK(b64url_decode(enc) == raw, "roundtrip_4bytes");
    CHECK(b64url_encode({'f'}) == "Zg" && b64url_decode("Zg") == std::vector<uint8_t>{'f'}, "rem1_canonical");
    CHECK(b64url_encode({'f', 'o'}) == "Zm8" && b64url_decode("Zm8") == (std::vector<uint8_t>{'f', 'o'}), "rem2_canonical");

    // Non-canonical trailing bits: "Zh" decodes to 'f' if low 4 bits ignored; "Zm9" decodes to "fo" if low 2 bits ignored!
    CHECK_THROWS(b64url_decode("Zh"), std::invalid_argument, "non_canonical_2char_tail_rejected");
    CHECK_THROWS(b64url_decode("Zm9"), std::invalid_argument, "non_canonical_3char_tail_rejected");
    CHECK_THROWS(b64url_decode("A"), std::invalid_argument, "invalid_len_mod4_eq_1");
    CHECK_THROWS(b64url_decode("Zg=="), std::invalid_argument, "padding_rejected");

    std::cout << "TESTS_PASSED=" << g_passed << " TESTS_FAILED=" << g_failed << std::endl;
    return g_failed == 0 ? 0 : 1;
}
