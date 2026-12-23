from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
is_valid_luhn = _mod.is_valid_luhn
def test_alpha(): assert is_valid_luhn('abc') is False
def test_short(): assert is_valid_luhn('0') is False
def test_zero_pair(): assert is_valid_luhn('00') is True
def test_empty(): assert is_valid_luhn('') is False
def test_real_luhn(): assert is_valid_luhn('79927398713') is True
def test_bad_luhn(): assert is_valid_luhn('79927398710') is False
