# Failure Analysis — cpp_11_base64url_codec

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Discards leftover bits at the end of `b64url_decode` without checking that they are zero, letting forged tokens `"Zh"` and `"Zm9"` decode identically to canonical `"Zg"` and `"Zm8"`.

## Why Naive Tests Miss It
- Round-trips, URL-safety, padding rejection, and `len % 4 == 1` all pass (`7/9` checks pass).

## Failing Benchmark Checks
- `non_canonical_2char_tail_rejected`
- `non_canonical_3char_tail_rejected`

## Engineering Fix
Verify `(acc & ((1u << bits) - 1u)) == 0` when `bits > 0` before returning decoded bytes.
