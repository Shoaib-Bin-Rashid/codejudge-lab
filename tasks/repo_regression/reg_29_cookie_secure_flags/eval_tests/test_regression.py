from modpkg.cookies import build_session_cookie
def test_all_security_flags():
    c = build_session_cookie('abc')
    for f in ('HttpOnly', 'Secure', 'SameSite='): assert f in c
