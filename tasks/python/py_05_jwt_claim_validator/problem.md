# Task py_05: Strict JWT Header & Claims Policy Validator

## Problem Statement
Implement `validate_jwt_policy(header: dict, claims: dict, policy: dict, now: int) -> tuple[bool, list[str]]`
that audits a decoded JWT header and payload against a security policy and returns `(is_valid, error_codes)`.

Policy fields:
- `allowed_algs` (set[str] | list[str]): explicit allowlist of signature algorithms (e.g. `{"RS256", "ES256"}`).
- `expected_iss` (str): required issuer (`iss`).
- `expected_aud` (str): required audience (`aud` may be a `str` OR a `list[str]`).
- `max_clock_skew_sec` (int, default `0`): allowed leeway for `exp` and `nbf`.
- `max_lifetime_sec` (int | None, default `None`): if set, `(exp - iat)` must not exceed `max_lifetime_sec`.
- `supported_crit` (set[str], default empty): critical header extensions understood by the verifier.

## Security Rules & Error Codes
1. `ALG_NONE_FORBIDDEN`: `alg` missing, non-string, or case-insensitively `"none"` (e.g., `"None"`, `"NONE"`).
2. `ALG_NOT_ALLOWED`: `alg` is not in `allowed_algs` (case-sensitive exact match after rejecting `none`).
3. `UNSUPPORTED_CRIT`: header contains `crit` (must be non-empty list of strings if present) with any extension not in `supported_crit` (or malformed `crit`).
4. `MISSING_EXP` / `TOKEN_EXPIRED`: `exp` must be an int/float (not bool!); if it is absent or not numeric (e.g. `True`) report `MISSING_EXP`. Otherwise report `TOKEN_EXPIRED` if `now >= exp + max_clock_skew_sec` (so `now == exp + max_clock_skew_sec - 1` is still valid).
5. `TOKEN_NOT_YET_VALID`: if `nbf` present, must be numeric (not bool) and `now + max_clock_skew_sec < nbf` triggers failure (a non-numeric `nbf` also reports this code). An absent `nbf` is not an error.
6. `INVALID_ISS`: `claims.get("iss") != expected_iss`.
7. `INVALID_AUD`: `expected_aud` must match `aud` (if `str`) or be an element of `aud` (if `list[str]`). Note: substring match in a string MUST NOT pass! A missing `aud` or any other type fails.
8. `EXCESSIVE_LIFETIME`: if `max_lifetime_sec is not None`, `iat` must be present numeric (not bool) and `(exp - iat) > max_lifetime_sec` (or `exp < iat`) fails; a missing/non-numeric `iat` or `exp` also reports this code. `exp - iat == max_lifetime_sec` is allowed.

Return `(len(errors) == 0, sorted(set(errors)))`.
All rules are evaluated independently, so one token can report several codes. `is_valid` is a `bool` and
`error_codes` is a list (empty when valid), sorted ascending with no duplicates. `now` may be passed by keyword.

## Examples
```python
policy = {"allowed_algs": {"RS256"}, "expected_iss": "iss", "expected_aud": "api",
          "max_clock_skew_sec": 30, "max_lifetime_sec": 3600}

validate_jwt_policy({"alg": "RS256"}, {"iss": "iss", "aud": ["x", "api"], "iat": 1000, "exp": 2000}, policy, now=2029)
# (True, [])

validate_jwt_policy({"alg": "HS256"}, {"iss": "iss", "aud": "api", "iat": 1000, "exp": 2000}, policy, now=2030)
# (False, ["ALG_NOT_ALLOWED", "TOKEN_EXPIRED"])

validate_jwt_policy({"alg": "none"}, {"iss": "iss", "aud": "api-proxy", "iat": 1000, "exp": True}, policy, now=2030)
# (False, ["ALG_NONE_FORBIDDEN", "EXCESSIVE_LIFETIME", "INVALID_AUD", "MISSING_EXP"])
```
