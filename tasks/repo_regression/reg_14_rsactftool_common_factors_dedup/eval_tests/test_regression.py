from gcd_pkg.finder import find_shared_factors

def test_duplicate_modulus_does_not_mask_shared_prime():
    p, q, r = 101, 103, 107
    n1, n2 = p * q, p * r
    res = find_shared_factors([n1, n1, n2])
    assert res[n1] == (p, q)
    assert res[n2] == (p, r)

def test_only_identical_moduli_returns_empty():
    n1 = 101 * 103
    assert find_shared_factors([n1, n1]) == {}
