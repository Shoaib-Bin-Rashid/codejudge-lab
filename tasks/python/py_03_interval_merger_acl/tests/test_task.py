import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
resolve_allowed_ports = mod.resolve_allowed_ports


def test_overlapping_allows_merged():
    assert resolve_allowed_ports([("ALLOW", 80, 100), ("ALLOW", 90, 120)]) == [(80, 120)]


def test_adjacent_allows_merged():
    assert resolve_allowed_ports([("ALLOW", 80, 80), ("ALLOW", 81, 82), ("ALLOW", 83, 83)]) == [(80, 83)]


def test_deny_splits_middle():
    assert resolve_allowed_ports([("ALLOW", 1, 100), ("DENY", 22, 23)]) == [(1, 21), (24, 100)]


def test_deny_precedence_independent_of_order():
    rules = [("DENY", 443, 443), ("ALLOW", 440, 445)]
    assert resolve_allowed_ports(rules) == [(440, 442), (444, 445)]


def test_deny_trims_left_boundary_exact():
    assert resolve_allowed_ports([("ALLOW", 100, 200), ("DENY", 50, 120)]) == [(121, 200)]


def test_deny_trims_right_boundary_exact():
    assert resolve_allowed_ports([("ALLOW", 100, 200), ("DENY", 180, 250)]) == [(100, 179)]


def test_full_coverage_and_boundary_ports():
    assert resolve_allowed_ports([("ALLOW", 0, 65535), ("DENY", 0, 0), ("DENY", 65535, 65535)]) == [(1, 65534)]


def test_invalid_rules_raise():
    with pytest.raises(ValueError):
        resolve_allowed_ports([("DROP", 80, 80)])
    with pytest.raises(ValueError):
        resolve_allowed_ports([("ALLOW", 100, 99)])
    with pytest.raises(ValueError):
        resolve_allowed_ports([("ALLOW", 0, 65536)])
