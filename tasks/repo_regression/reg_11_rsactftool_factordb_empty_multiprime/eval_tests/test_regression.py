from factordb_pkg.parser import extract_nontrivial_factors

def test_none_and_empty_return_empty():
    assert extract_nontrivial_factors(15, None) == []
    assert extract_nontrivial_factors(15, []) == []
    assert extract_nontrivial_factors(17, [17]) == []

def test_biprime_and_multiprime_preserved():
    assert extract_nontrivial_factors(3 * 5, [3, 5]) == [3, 5]
    assert extract_nontrivial_factors(3 * 5 * 7, [3, 5, 7]) == [3, 5, 7]

def test_invalid_product_or_trivial_rejected():
    assert extract_nontrivial_factors(15, [1, 15]) == []
    assert extract_nontrivial_factors(15, [3, 7]) == []
