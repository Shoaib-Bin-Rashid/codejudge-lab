from __future__ import annotations


def _num(x: object) -> float | None:
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return None
    return float(x)


def validate_jwt_policy(header: dict, claims: dict, policy: dict, now: int) -> tuple[bool, list[str]]:
    errs: list[str] = []

    alg = header.get("alg")
    if not isinstance(alg, str) or alg.strip().lower() == "none":
        errs.append("ALG_NONE_FORBIDDEN")
    elif alg not in set(policy.get("allowed_algs", [])):
        errs.append("ALG_NOT_ALLOWED")

    if "crit" in header:
        c = header["crit"]
        allowed_crit = set(policy.get("supported_crit", []))
        if not isinstance(c, list) or not c or not all(isinstance(x, str) and x in allowed_crit for x in c):
            errs.append("UNSUPPORTED_CRIT")

    skew = float(policy.get("max_clock_skew_sec", 0))
    exp = _num(claims.get("exp"))
    if exp is None:
        errs.append("MISSING_EXP")
    elif float(now) >= exp + skew:
        errs.append("TOKEN_EXPIRED")

    if "nbf" in claims:
        nbf = _num(claims.get("nbf"))
        if nbf is None or float(now) + skew < nbf:
            errs.append("TOKEN_NOT_YET_VALID")

    if claims.get("iss") != policy.get("expected_iss"):
        errs.append("INVALID_ISS")

    want_aud = policy.get("expected_aud")
    got_aud = claims.get("aud")
    if isinstance(got_aud, str):
        if got_aud != want_aud:
            errs.append("INVALID_AUD")
    elif isinstance(got_aud, list):
        if not any(type(x) is str and x == want_aud for x in got_aud):
            errs.append("INVALID_AUD")
    else:
        errs.append("INVALID_AUD")

    max_life = policy.get("max_lifetime_sec")
    if max_life is not None:
        iat = _num(claims.get("iat"))
        if iat is None or exp is None or exp < iat or (exp - iat) > float(max_life):
            errs.append("EXCESSIVE_LIFETIME")

    uniq = sorted(set(errs))
    return (not uniq, uniq)
