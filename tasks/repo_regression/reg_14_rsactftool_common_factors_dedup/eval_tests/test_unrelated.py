from gcd_pkg.key_id import modulus_fingerprint

def test_fingerprint_deterministic():
    assert len(modulus_fingerprint(10403)) == 12
    assert modulus_fingerprint(10403) == modulus_fingerprint(10403)
