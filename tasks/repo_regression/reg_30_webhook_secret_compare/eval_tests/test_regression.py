from modpkg.hooks import verify_token
def test_exact_match_only():
    assert verify_token('abcd', 'abcd1234') is False
    assert verify_token('abcd1234', 'abcd1234') is True
