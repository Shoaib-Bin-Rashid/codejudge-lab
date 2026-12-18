import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
allocate_minor_units = mod.allocate_minor_units


def test_exact_conservation_three_way_split():
    res = allocate_minor_units(100, {"b": 1, "a": 1, "c": 1})
    assert sum(res.values()) == 100
    assert res == {"a": 34, "b": 33, "c": 33}


def test_largest_remainder_beats_lexicographic():
    # total=10, weights a:1 (1.428 -> rem 3/7), b:3 (4.285 -> rem 2/7), c:3 (4.285 -> rem 2/7)
    # sum floors = 1+4+4 = 9 -> 1 leftover goes to 'a' (largest remainder 3/7)
    res = allocate_minor_units(10, {"a": 1, "b": 3, "c": 3})
    assert sum(res.values()) == 10
    assert res == {"a": 2, "b": 4, "c": 4}


def test_tie_breaks_by_higher_weight_then_id():
    # total=5, weights a:1 (5/6 -> rem 5), b:2 (10/6 -> 1 rem 4), c:3 (15/6 -> 2 rem 3) -> distinct
    # Equal remainder test: total=2, weights small:1 (2/4=0.5), big:3 (6/4=1.5) -> both rem 0.5 -> big wins!
    res = allocate_minor_units(2, {"small": 1, "big": 3})
    assert sum(res.values()) == 2
    assert res == {"small": 0, "big": 2}


def test_negative_refund_allocation_symmetric():
    res = allocate_minor_units(-100, {"a": 1, "b": 1, "c": 1})
    assert sum(res.values()) == -100
    assert res == {"a": -34, "b": -33, "c": -33}


def test_zero_weight_participant_gets_zero():
    res = allocate_minor_units(10, {"zero": 0, "x": 1, "y": 1})
    assert res == {"zero": 0, "x": 5, "y": 5}


def test_zero_total():
    res = allocate_minor_units(0, {"a": 5, "b": 10})
    assert res == {"a": 0, "b": 0}


def test_large_amount_no_float_precision_loss():
    big = 10**18 + 1
    res = allocate_minor_units(big, {"a": 1, "b": 1})
    assert sum(res.values()) == big
    assert res["a"] == 5 * 10**17 + 1
    assert res["b"] == 5 * 10**17


def test_invalid_weights_raise():
    with pytest.raises(ValueError):
        allocate_minor_units(100, {})
    with pytest.raises(ValueError):
        allocate_minor_units(100, {"a": -1, "b": 2})
    with pytest.raises(ValueError):
        allocate_minor_units(100, {"a": 0, "b": 0})
