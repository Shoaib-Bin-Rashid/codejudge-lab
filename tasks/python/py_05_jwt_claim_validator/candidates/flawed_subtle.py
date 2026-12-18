from __future__ import annotations


def validate_jwt_policy(header: dict, claims: dict, policy: dict, now: int) -> tuple[bool, list[str]]:
    # Subtle security bugs:
    # 1. Checks `expected_aud in aud` without checking type -> substring bypass when aud is str ("api-admin" matches "api")!
    # 2. Checks `alg == "none"` case-sensitively, allowing "None" if policy check order slips, and forgets `crit` header!
    # 3. `isinstance(True, int)` is True in Python, accepting bool exp/nbf!
    errors = set()
    allowed = set(policy.get("allowed_algs", []))
    skew = policy.get("max_clock_skew_sec", 0)

    alg = header.get("alg")
    if alg is None or alg == "none":
        errors.add("ALG_NONE_FORBIDDEN")
    elif alg not in allowed:
        errors.add("ALG_NOT_ALLOWED")

    exp = claims.get("exp")
    if not isinstance(exp, (int, float)):
        errors.add("MISSING_EXP")
    elif now >= exp + skew:
        errors.add("TOKEN_EXPIRED")

    if "nbf" in claims and (not isinstance(claims["nbf"], (int, float)) or now + skew < claims["nbf"]):
        errors.add("TOKEN_NOT_YET_VALID")

    if claims.get("iss") != policy.get("expected_iss"):
        errors.add("INVALID_ISS")

    aud = claims.get("aud")
    if aud is None or policy.get("expected_aud") not in aud:
        errors.add("INVALID_AUD")

    max_life = policy.get("max_lifetime_sec")
    if max_life is not None:
        iat = claims.get("iat")
        if not isinstance(iat, (int, float)) or not isinstance(exp, (int, float)) or (exp - iat) > max_life:
            errors.add("EXCESSIVE_LIFETIME")

    ordered = sorted(errors)
    return (len(ordered) == 0, ordered)
