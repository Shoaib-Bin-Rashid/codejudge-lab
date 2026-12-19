from hints_pkg.format_hints import MultiTypeData

def test_equal_instances_and_ne_consistency():
    a = MultiTypeData(b'hello', encoding='utf-8', show_hex=False)
    b = MultiTypeData(b'hello', encoding='utf-8', show_hex=False)
    assert a == b
    assert not (a != b)

def test_different_metadata_not_equal_on_both_eq_and_ne():
    a = MultiTypeData(b'hello', encoding='utf-8', show_hex=False)
    c = MultiTypeData(b'hello', encoding='utf-16-le', show_hex=False)
    d = MultiTypeData(b'hello', encoding='utf-8', show_hex=True)
    assert not (a == c)
    assert a != c
    assert not (a == d)
    assert a != d
    assert (a == b'hello') is False
    assert (a != b'hello') is True
