# Failure Analysis — `py_22_oauth_pkce_verifier`

## Defect Summary
`candidates/flawed_subtle.py` passes RFC 7636 S256 vector, length validation, expiry, and mismatch tests (`6/8 = 75.0%`), yet harbors two critical OAuth 2.0 vulnerabilities:
1. **PKCE Method Downgrade:** Accepting `method="plain"` lets a man-in-the-middle intercepting the authorization request recover the raw verifier directly from `code_challenge`.
2. **Authorization Code Replay:** Failing to burn `auth_code` after first successful redemption permits unbounded token re-issuance before `expires_at`.

## Failing Benchmark Tests & Remediation
Caught deterministically by `test_rejects_plain_downgrade_attack` and `test_single_use_prevents_authorization_code_replay`.
