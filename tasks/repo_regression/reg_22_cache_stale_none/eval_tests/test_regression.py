from modpkg.cache import cached_get
def test_falsy_none_cached():
    calls = [0]
    def ld(_): calls[0] += 1; return None
    st = {}
    assert cached_get(st, 'x', ld) is None
    assert cached_get(st, 'x', ld) is None and calls[0] == 1
