from numlib.ops import is_pow2, list_prod

def test_list_prod_large_no_recursion_error():
    assert list_prod([]) == 1
    assert list_prod([2, 3, 5]) == 30
    assert list_prod([1] * 2500) == 1

def test_is_pow2_boundaries():
    assert is_pow2(0) is False
    assert is_pow2(-2) is False
    assert is_pow2(1) is True
    assert is_pow2(1024) is True
    assert is_pow2(12) is False
