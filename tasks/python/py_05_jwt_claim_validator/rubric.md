# Grading Rubric — py_05_jwt_claim_validator (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Audience exact matching | 25 | Supports string or list[str] without substring-match bypass |
| `alg: none` & allowlist | 25 | Rejects mixed-case `"None"` as `ALG_NONE_FORBIDDEN`; enforces allowlist |
| `crit` header enforcement | 20 | Rejects unknown or malformed `crit` headers per RFC 7515 |
| Numeric type safety (`bool` guard) | 15 | Rejects Python `bool` masquerading as `int` for `exp`/`nbf`/`iat` |
| Skew & lifetime checks | 15 | Exact boundary checks for `exp`, `nbf`, and `exp - iat` |
