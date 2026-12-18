from __future__ import annotations


def _is_num(val: object) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def validate_jwt_policy(header: dict, claims: dict, policy: dict, now: int) -> tuple[bool, list[str]]:
    errors: set[str] = set()
    allowed_algs = set(policy.get("allowed_algs", ()))
    skew = int(policy.get("max_clock_skew_sec", 0))
    supported_crit = set(policy.get("supported_crit", ()))

    alg = header.get("alg")
    if not isinstance(alg, str) or alg.strip().lower() == "none":
        errors.add("ALG_NONE_FORBIDDEN")
    elif alg not in allowed_algs:
        errors.add("ALG_NOT_ALLOWED")

    if "crit" in header:
        crit = header["crit"]
        if (
            not isinstance(crit, list)
            or len(crit) == 0
            or any(not isinstance(c, str) or c not in supported_crit for c in crit)
        ):
            errors.add("UNSUPPORTED_CRIT")

    exp = claims.get("exp")
    if not _is_num(exp):
        errors.add("MISSING_EXP")
    else:
        if now >= exp + skew:
            errors.add("TOKEN_EXPIRED")

    if "nbf" in claims:
        nbf = claims["nbf"]
        if not _is_num(nbf) or (now + skew < nbf):
            errors.add("TOKEN_NOT_YET_VALID")

    if claims.get("iss") != policy.get("expected_iss"):
        errors.add("INVALID_ISS")

    expected_aud = policy.get("expected_aud")
    aud = claims.get("aud")
    aud_ok = False
    if isinstance(aud, str):
        aud_ok = aud == expected_aud
    elif isinstance(aud, list):
        aud_ok = any(isinstance(item, str) and item == expected_aud for item in aud)
    if not aud_ok:
        errors.add("INVALID_AUD")

    max_life = policy.get("max_lifetime_sec")
    if max_life is not None:
        iat = claims.get("iat")
        if not _is_num(iat) or not _is_num(exp) or (exp < iat) or (exp - iat > max_life):
            errors.add("EXCESSIVE_LIFETIME")

    ordered = sorted(errors)
    return (len(ordered) == 0, ordered)
