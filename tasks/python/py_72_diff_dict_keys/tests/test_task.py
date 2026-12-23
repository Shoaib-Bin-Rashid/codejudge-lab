from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
dict_diff = _mod.dict_diff
def test_same(): assert dict_diff({'a':1}, {'a':1}) == {'added':set(),'removed':set(),'changed':set()}
def test_add(): assert dict_diff({}, {'a':1})['added'] == {'a'}
def test_rem(): assert dict_diff({'a':1}, {})['removed'] == {'a'}
def test_empty(): assert dict_diff({}, {}) == {'added':set(),'removed':set(),'changed':set()}
def test_changed(): assert dict_diff({'a':1}, {'a':2})['changed'] == {'a'}
def test_falsy_changed(): assert dict_diff({'a':0}, {'a':False})['changed'] == set() and dict_diff({'a':None}, {'a':0})['changed'] == {'a'}
