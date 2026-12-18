import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
PKCEStore = mod.PKCEStore
compute_s256_challenge = mod.compute_s256_challenge

# RFC 7636 Appendix B test vector
RFC_VERIFIER = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
RFC_CHALLENGE = "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"


def test_rfc7636_appendix_b_vector():
    assert compute_s256_challenge(RFC_VERIFIER) == RFC_CHALLENGE


def test_rejects_short_long_and_illegal_verifiers():
    with pytest.raises(ValueError):
        compute_s256_challenge("a" * 42)
    with pytest.raises(ValueError):
        compute_s256_challenge("a" * 129)
    with pytest.raises(ValueError):
        compute_s256_challenge("a" * 42 + "!")


def test_valid_registration_and_redemption_at_boundary():
    store = PKCEStore()
    store.register("code-1", RFC_CHALLENGE, "S256", expires_at=1000)
    assert store.redeem("code-1", RFC_VERIFIER, now=1000) is True


def test_expired_code_rejected():
    store = PKCEStore()
    store.register("code-exp", RFC_CHALLENGE, "S256", expires_at=1000)
    assert store.redeem("code-exp", RFC_VERIFIER, now=1001) is False


def test_wrong_verifier_and_unknown_code_rejected():
    store = PKCEStore()
    store.register("code-2", RFC_CHALLENGE, "S256", expires_at=2000)
    wrong = "A" * 43
    assert store.redeem("code-2", wrong, now=1500) is False
    assert store.redeem("unknown", RFC_VERIFIER, now=1500) is False
    # Failed attempt does not break valid redemption later
    assert store.redeem("code-2", RFC_VERIFIER, now=1501) is True


def test_rejects_padded_challenge_and_duplicate_code():
    store = PKCEStore()
    with pytest.raises(ValueError):
        store.register("code-pad", RFC_CHALLENGE + "=", "S256", expires_at=2000)
    store.register("dup", RFC_CHALLENGE, "S256", expires_at=2000)
    with pytest.raises(ValueError):
        store.register("dup", RFC_CHALLENGE, "S256", expires_at=2000)


def test_rejects_plain_downgrade_attack():
    store = PKCEStore()
    with pytest.raises(ValueError):
        store.register("code-plain", RFC_VERIFIER, "plain", expires_at=2000)


def test_single_use_prevents_authorization_code_replay():
    store = PKCEStore()
    store.register("code-once", RFC_CHALLENGE, "S256", expires_at=2000)
    assert store.redeem("code-once", RFC_VERIFIER, now=1000) is True
    assert store.redeem("code-once", RFC_VERIFIER, now=1001) is False
    with pytest.raises(ValueError):
        store.register("code-once", RFC_CHALLENGE, "S256", expires_at=3000)
