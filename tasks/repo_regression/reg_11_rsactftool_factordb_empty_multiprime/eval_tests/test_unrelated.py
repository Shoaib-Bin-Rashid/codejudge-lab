from factordb_pkg.format_util import normalize_modulus

def test_normalize_modulus():
    assert normalize_modulus(42) == 42
    assert normalize_modulus(' 0x2a ') == 42
    assert normalize_modulus('105') == 105
