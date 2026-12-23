from modpkg.billing import split_cents
def test_exact_conservation():
    parts = split_cents(100, 3)
    assert sum(parts) == 100 and parts == [34, 33, 33]
