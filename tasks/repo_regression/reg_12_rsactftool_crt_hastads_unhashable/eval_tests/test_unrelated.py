from rsa_crt.hastads import _icbrt

def test_icbrt_exact():
    assert _icbrt(0) == 0
    assert _icbrt(27) == 3
    assert _icbrt(42 ** 3) == 42
