from modpkg.cors import origin_allowed
def test_evil_subdomain_blocked():
    assert origin_allowed('https://app.example.com.evil.test', {'https://app.example.com'}) is False
    assert origin_allowed('https://app.example.com', {'https://app.example.com'}) is True
