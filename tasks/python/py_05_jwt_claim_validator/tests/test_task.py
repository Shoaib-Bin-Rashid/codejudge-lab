from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
validate_jwt_policy = mod.validate_jwt_policy

POLICY = {
    "allowed_algs": {"RS256", "ES256"},
    "expected_iss": "https://auth.example.com",
    "expected_aud": "api",
    "max_clock_skew_sec": 30,
    "max_lifetime_sec": 3600,
    "supported_crit": {"b64"},
}


def test_valid_token_passes():
    ok, errs = validate_jwt_policy(
        {"alg": "RS256", "typ": "JWT"},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 1000, "exp": 2000, "nbf": 1000},
        POLICY,
        now=1500,
    )
    assert ok is True and errs == []


def test_aud_list_passes():
    ok, errs = validate_jwt_policy(
        {"alg": "ES256"},
        {"iss": "https://auth.example.com", "aud": ["billing", "api"], "iat": 1000, "exp": 2000},
        POLICY,
        now=1500,
    )
    assert ok is True and errs == []


def test_aud_substring_attack_rejected():
    ok, errs = validate_jwt_policy(
        {"alg": "RS256"},
        {"iss": "https://auth.example.com", "aud": "malicious-api-proxy", "iat": 1000, "exp": 2000},
        POLICY,
        now=1500,
    )
    assert ok is False and "INVALID_AUD" in errs


def test_alg_none_mixed_case_rejected():
    ok, errs = validate_jwt_policy(
        {"alg": "None"},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 1000, "exp": 2000},
        POLICY,
        now=1500,
    )
    assert ok is False and "ALG_NONE_FORBIDDEN" in errs


def test_unsupported_crit_header_rejected():
    ok, errs = validate_jwt_policy(
        {"alg": "RS256", "crit": ["exp_ext"]},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 1000, "exp": 2000},
        POLICY,
        now=1500,
    )
    assert ok is False and "UNSUPPORTED_CRIT" in errs


def test_bool_exp_rejected():
    ok, errs = validate_jwt_policy(
        {"alg": "RS256"},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 0, "exp": True},
        POLICY,
        now=0,
    )
    assert ok is False and "MISSING_EXP" in errs


def test_clock_skew_boundaries():
    ok, _ = validate_jwt_policy(
        {"alg": "RS256"},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 1000, "exp": 2000, "nbf": 1020},
        POLICY,
        now=2029,
    )
    assert ok is True
    ok2, errs2 = validate_jwt_policy(
        {"alg": "RS256"},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 1000, "exp": 2000},
        POLICY,
        now=2030,
    )
    assert ok2 is False and "TOKEN_EXPIRED" in errs2


def test_excessive_lifetime_rejected():
    ok, errs = validate_jwt_policy(
        {"alg": "RS256"},
        {"iss": "https://auth.example.com", "aud": "api", "iat": 1000, "exp": 5000},
        POLICY,
        now=1500,
    )
    assert ok is False and "EXCESSIVE_LIFETIME" in errs
