from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
dollars_to_cents = _mod.dollars_to_cents
def test_whole(): assert dollars_to_cents('10') == 1000
def test_one_dec(): assert dollars_to_cents('1.5') == 150
def test_zero(): assert dollars_to_cents('0.00') == 0
def test_neg(): assert dollars_to_cents('-2.50') == -250
def test_float_trap(): assert dollars_to_cents('19.99') == 1999
def test_subcent_rejected():
    with pytest.raises(ValueError): dollars_to_cents('1.234')
