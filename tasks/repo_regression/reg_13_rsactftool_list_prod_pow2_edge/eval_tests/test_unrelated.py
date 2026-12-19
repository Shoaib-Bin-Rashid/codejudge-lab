from numlib.parity import is_even

def test_is_even():
    assert is_even(0) is True
    assert is_even(3) is False
