# Task `py_22_oauth_pkce_verifier`: RFC 7636 OAuth 2.0 PKCE (`S256`) Verifier

## Problem Statement
Implement `PKCEStore`, an OAuth 2.0 authorization code PKCE (`S256`) registration and redemption verifier enforcing RFC 7636 constraints and single-use replay protection.

## Functional Requirements
`compute_s256_challenge` is a module-level function; `PKCEStore()` takes no constructor arguments.

1. `compute_s256_challenge(code_verifier: str) -> str`
   - Validate `code_verifier`: length `43 <= len <= 128`, all characters in RFC 3986 unreserved charset `[A-Za-z0-9\-._~]`. Reject invalid verifiers with `ValueError`.
   - Return `BASE64URL-ENCODE(SHA256(ASCII(code_verifier)))` **without** `=` padding characters.
2. `PKCEStore.register(auth_code: str, code_challenge: str, method: str, expires_at: int) -> None`
   - Reject any `method != "S256"` (disallow `"plain"` downgrade attacks) with `ValueError`.
   - Validate `code_challenge` is a 43-character unpadded base64url string (`[A-Za-z0-9\-_]{43}`). Reject invalid or `=`-padded challenges with `ValueError`.
   - Reject duplicate `auth_code` registration with `ValueError`. An `auth_code` can be registered only once per store: registering it again raises `ValueError` even after it has been redeemed.
3. `PKCEStore.redeem(auth_code: str, code_verifier: str, now: int) -> bool`
   - Return `False` if `auth_code` is unknown, already redeemed, or expired (`now > expires_at`; `now == expires_at` is still valid).
   - Return `False` if `code_verifier` fails RFC 7636 syntax/length validation.
   - Compute `expected = compute_s256_challenge(code_verifier)` and compare with stored `code_challenge` using constant-time `hmac.compare_digest`.
   - Return `True` only when the challenges are equal; otherwise return `False`. `redeem` never raises for a bad verifier and returns a real `bool`.
   - **Single-use burn-on-success:** When redemption succeeds, mark `auth_code` permanently consumed so any subsequent `redeem()` call with the same `auth_code` returns `False`.
   - A failed attempt (wrong or malformed `code_verifier`) MUST NOT consume the code: a later `redeem()` with the correct verifier, before expiry, still returns `True`.
   - Invalid verification attempts must NOT reveal or mutate another code's state.
   - `expires_at` and `now` may be passed by keyword.

## Example
RFC 7636 Appendix B vector:
```python
verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
challenge = "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"
compute_s256_challenge(verifier)                     # == challenge

store = PKCEStore()
store.register("code-1", challenge, "S256", expires_at=1000)
store.redeem("code-1", "A" * 43, now=999)            # False (wrong verifier, code not consumed)
store.redeem("code-1", verifier, now=1000)           # True  (now == expires_at is allowed)
store.redeem("code-1", verifier, now=1000)           # False (already redeemed)
store.register("code-1", challenge, "S256", expires_at=3000)   # ValueError (duplicate auth_code)
store.register("code-2", challenge, "plain", expires_at=3000)  # ValueError (method)
```
