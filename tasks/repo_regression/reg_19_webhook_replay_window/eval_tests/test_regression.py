from modpkg.verifier import is_fresh
def test_old_replay_rejected():
    assert is_fresh(100, 1000, 300) is False
    assert is_fresh(950, 1000, 300) is True
