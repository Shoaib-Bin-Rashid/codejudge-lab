import pytest
from rsa_crt.crt import chinese_remainder
from rsa_crt.hastads import hastads_recover_cube

def test_crt_works_on_lists():
    assert chinese_remainder([3, 5, 7], [2, 3, 2]) == 23

def test_crt_rejects_empty_and_mismatch():
    with pytest.raises(ValueError):
        chinese_remainder([], [])
    with pytest.raises(ValueError):
        chinese_remainder([3, 5, 7], [2, 3])

def test_hastad_cube_recovery():
    m = 42
    moduli = [101 * 103, 107 * 109, 113 * 127]
    cts = [pow(m, 3, n) for n in moduli]
    assert hastads_recover_cube(moduli, cts) == m
