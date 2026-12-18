import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
parse_semver = mod.parse_semver
compare_semver = mod.compare_semver
satisfies = mod.satisfies


def test_core_comparison_and_build_ignored():
    assert compare_semver("1.2.3+build.1", "1.2.3+build.999") == 0
    assert compare_semver("1.2.4", "1.2.3") == 1
    assert compare_semver("1.0.0-rc.1", "1.0.0") == -1


def test_numeric_prerelease_precedence():
    assert compare_semver("1.0.0-alpha.2", "1.0.0-alpha.10") == -1
    assert compare_semver("1.0.0-1", "1.0.0-alpha") == -1


def test_leading_zeros_rejected():
    with pytest.raises(ValueError):
        parse_semver("01.2.3")
    with pytest.raises(ValueError):
        parse_semver("1.0.0-01")


def test_caret_major_and_zero_major_rules():
    assert satisfies("1.9.5", "^1.2.3") is True
    assert satisfies("2.0.0", "^1.2.3") is False
    assert satisfies("0.2.9", "^0.2.3") is True
    assert satisfies("0.3.0", "^0.2.3") is False
    assert satisfies("0.0.3", "^0.0.3") is True
    assert satisfies("0.0.4", "^0.0.3") is False


def test_tilde_range():
    assert satisfies("1.2.9", "~1.2.3") is True
    assert satisfies("1.3.0", "~1.2.3") is False


def test_prerelease_blocked_unless_explicitly_opted_in():
    assert satisfies("1.3.0-alpha.1", "^1.2.0") is False
    assert satisfies("1.2.0-beta.2", ">=1.2.0-beta.1 <2.0.0") is True
    assert satisfies("1.3.0-beta.1", ">=1.2.0-beta.1 <2.0.0") is False


def test_compound_range():
    assert satisfies("2.4.1", ">=2.0.0 <3.0.0") is True
    assert satisfies("3.0.0", ">=2.0.0 <3.0.0") is False


def test_exact_match():
    assert satisfies("1.0.0", "=1.0.0") is True
    assert satisfies("1.0.1", "1.0.0") is False
