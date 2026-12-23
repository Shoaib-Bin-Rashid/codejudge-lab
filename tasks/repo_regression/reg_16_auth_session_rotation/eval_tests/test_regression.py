from modpkg.session import rotate_session
def test_old_sid_revoked():
    s = {'s1': 'alice'}
    nxt = rotate_session(s, 's1')
    assert 's1' not in s and s[nxt] == 'alice'
