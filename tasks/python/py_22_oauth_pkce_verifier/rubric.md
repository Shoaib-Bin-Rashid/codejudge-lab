# Evaluation Rubric — `py_22_oauth_pkce_verifier`

| Criterion | Weight | Pass Criteria | Fail-Closed Trigger |
| :--- | :---: | :--- | :--- |
| RFC 7636 S256 Vector & Charset | 25% | Matches RFC 7636 Appendix B vector without `=` padding; enforces `[A-Za-z0-9\-._~]{43,128}` | Accepting short/illegal verifiers or padded challenges |
| Downgrade Resistance (`S256` Only) | 25% | Rejects `"plain"` and unknown methods at registration time | Permitting `method="plain"` downgrade |
| Single-Use Replay Protection | 30% | Permanently burns `auth_code` upon successful redemption and blocks re-registration | Allowing repeated `redeem()` calls on the same `auth_code` |
| Expiry & Constant-Time Comparison | 20% | Enforces `now <= expires_at` and uses `hmac.compare_digest` | Accepting expired codes or non-constant-time comparison |

## Verdict Policy
- Allowing `plain` downgrade OR authorization code replay caps the score at `<= 35/100` (`FAIL`).
