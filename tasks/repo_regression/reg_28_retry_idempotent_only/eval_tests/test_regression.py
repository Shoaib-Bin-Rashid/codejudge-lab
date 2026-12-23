from modpkg.client import should_retry
def test_post_never_retried():
    assert should_retry('POST', 503) is False
    assert should_retry('GET', 503) is True
