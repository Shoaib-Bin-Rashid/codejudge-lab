# Task `py_22_oauth_pkce_verifier`: RFC 7636 OAuth 2.0 PKCE (`S256`) Verifier

## Problem Statement
Implement `PKCEStore`, an OAuth 2.0 authorization code PKCE (`S256`) registration and redemption verifier enforcing RFC 7636 constraints and single-use replay protection.

## Functional Requirements
1. `compute_s256_challenge(code_verifier: str) -> str`
   - Validate `code_verifier`: length `43 <= len <= 128`, all characters in RFC 3986 unreserved charset `[A-Za-z0-9\-._~]`. Reject invalid verifiers with `ValueError`.
   - Return `BASE64URL-ENCODE(SHA256(ASCII(code_verifier)))` **without** `=` padding characters.
2. `PKCEStore.register(auth_code: str, code_challenge: str, method: str, expires_at: int) -> None`
   - Reject any `method != "S256"` (disallow `"plain"` downgrade attacks) with `ValueError`.
   - Validate `code_challenge` is a 43-character unpadded base64url string (`[A-Za-z0-9\-_]{43}`). Reject invalid or `=`-padded challenges with `ValueError`.
   - Reject duplicate `auth_code` registration with `ValueError`.
3. `PKCEStore.redeem(auth_code: str, code_verifier: str, now: int) -> bool`
   - Return `False` if `auth_code` is unknown, already redeemed, or expired (`now > expires_at`).
   - Return `False` if `code_verifier` fails RFC 7636 syntax/length validation.
   - Compute `expected = compute_s256_challenge(code_verifier)` and compare with stored `code_challenge` using constant-time `hmac.compare_digest`.
   - **Single-use burn-on-success (and burn-on-mismatch optional/documented):** When redemption succeeds, mark `auth_code` permanently consumed so any subsequent `redeem()` call with the same `auth_code` returns `False`.
   - Invalid verification attempts must NOT reveal or mutate another code's state.
