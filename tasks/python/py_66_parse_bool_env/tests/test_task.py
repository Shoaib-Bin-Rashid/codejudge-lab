from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
parse_bool = _mod.parse_bool
def test_none(): assert parse_bool(None, True) is True
def test_empty(): assert parse_bool('', False) is False
def test_one(): assert parse_bool('1') is True
def test_yes(): assert parse_bool('YES') is True
def test_false_str(): assert parse_bool('false') is False
def test_invalid():
    with pytest.raises(ValueError): parse_bool('maybe')
