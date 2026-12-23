from modpkg.limiter import allow_req
def test_rejected_not_recorded():
    ev = [0.0, 0.1]
    assert allow_req(ev, 0.2, 1.0, 2) is False
    assert len(ev) == 2
