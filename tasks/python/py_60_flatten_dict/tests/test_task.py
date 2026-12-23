from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
flatten_dict = _mod.flatten_dict
def test_two(): assert flatten_dict({'a':{'b':1}}) == {'a.b':1}
def test_sep(): assert flatten_dict({'a':{'b':1}}, '/') == {'a/b':1}
def test_multi(): assert flatten_dict({'a':{'b':1,'c':2}}) == {'a.b':1,'a.c':2}
def test_empty(): assert flatten_dict({}) == {}
def test_scalar_kept(): assert flatten_dict({'x': 9}) == {'x': 9}
def test_three_levels(): assert flatten_dict({'a':{'b':{'c':3}}}) == {'a.b.c': 3}
