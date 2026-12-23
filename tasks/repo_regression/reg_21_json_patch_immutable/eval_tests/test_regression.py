from modpkg.patcher import apply_set
def test_original_unmutated():
    orig = {'a': 1}
    res = apply_set(orig, 'b', 2)
    assert orig == {'a': 1} and res == {'a': 1, 'b': 2}
