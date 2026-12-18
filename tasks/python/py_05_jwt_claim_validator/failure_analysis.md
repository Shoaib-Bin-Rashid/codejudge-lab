# Failure Analysis — py_05_jwt_claim_validator

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Uses `policy["expected_aud"] not in aud`, which in Python performs a **substring search** when `aud` is a string (`"api" in "malicious-api-proxy"` evaluates to `True`), enabling cross-service token confusion!
2. Ignores the RFC 7515 `crit` header completely.
3. Accepts `exp=True` because `isinstance(True, int)` is `True` in Python.
4. Fails to normalize case before checking `"none"`.

## Failing Benchmark Tests
- `test_aud_substring_attack_rejected`
- `test_alg_none_mixed_case_rejected`
- `test_unsupported_crit_header_rejected`
- `test_bool_exp_rejected`
