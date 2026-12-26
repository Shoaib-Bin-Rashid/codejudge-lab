# Task cpp_11: Strict RFC 4648 Base64URL Encoder/Decoder (C++17)

## Problem Statement
Implement (header-only, global namespace; the header must include `<cstdint>` so that `uint8_t` is usable unqualified by callers):
1. `std::string b64url_encode(const std::vector<uint8_t>& data)`: unpadded Base64URL (`A-Z`, `a-z`, `0-9`, `-`, `_`, zero `'='` padding). Output length is `ceil(4 * n / 3)` for `n` input bytes; unused low bits of the last character are zero. Empty input encodes to `""`.
2. `std::vector<uint8_t> b64url_decode(const std::string& encoded)` (inverse of the encoder; `""` decodes to an empty vector):
   - Rejects invalid alphabet characters (`+`, `/`, `=`, whitespace) by throwing `std::invalid_argument`.
   - Rejects impossible length `encoded.size() % 4 == 1` by throwing `std::invalid_argument`.
   - **RFC 4648 Section 3.5 Canonicality Guard:** Rejects non-zero trailing unused pad bits! (For example, 2-char tail has 4 unused low bits that MUST be `0`; 3-char tail has 2 unused low bits that MUST be `0`. Otherwise two distinct Base64URL tokens decode to identical bytes, enabling JWT/signature malleability!)

## Examples
- `b64url_encode({'f'}) == "Zg"`, `b64url_encode({'f','o'}) == "Zm8"`, `b64url_encode({0xFB, 0xFF}) == "-_8"`.
- `b64url_decode("-_8") == {0xFB, 0xFF}`; `b64url_decode("-_9")`, `b64url_decode("Zh")`, `b64url_decode("A")` and `b64url_decode("Zg==")` throw `std::invalid_argument`.
