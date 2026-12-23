from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
compare_semver = _mod.compare_semver
def test_basic(): assert compare_semver("1.2.3", "1.2.4") == -1
def test_equal_build(): assert compare_semver("1.0.0+build1", "1.0.0+build2") == 0
def test_major(): assert compare_semver("2.0.0", "1.9.9") == 1
def test_invalid():
    with pytest.raises(ValueError): compare_semver("01.0.0", "1.0.0")
def test_prerelease_lower(): assert compare_semver("1.0.0-alpha", "1.0.0") == -1
def test_prerelease_numeric(): assert compare_semver("1.0.0-1", "1.0.0-alpha") == -1
