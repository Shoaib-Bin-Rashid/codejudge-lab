from modpkg.health import ping
def test_health(): assert ping() == 'ok'
