from modpkg.jwt_check import is_expired
def test_leeway_respected():
    assert is_expired(100, 105, 10) is False
    assert is_expired(100, 110, 10) is True
