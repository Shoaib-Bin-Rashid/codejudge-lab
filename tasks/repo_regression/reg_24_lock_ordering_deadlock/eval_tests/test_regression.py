from modpkg.transfer import lock_pair
def test_canonical_order():
    assert lock_pair('acct_b', 'acct_a') == ('acct_a', 'acct_b')
    assert lock_pair('acct_a', 'acct_b') == ('acct_a', 'acct_b')
