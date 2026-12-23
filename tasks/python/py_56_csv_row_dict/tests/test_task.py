from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
zip_row = _mod.zip_row
def test_ok(): assert zip_row(['a','b'], ['1','2']) == {'a':'1','b':'2'}
def test_empty(): assert zip_row([], []) == {}
def test_single(): assert zip_row(['k'], ['v']) == {'k':'v'}
def test_keep(): assert zip_row(['x','y'], ['0','']) == {'x':'0','y':''}
def test_len_mismatch():
    with pytest.raises(ValueError): zip_row(['a'], ['1','2'])
def test_dup_header():
    with pytest.raises(ValueError): zip_row(['a','a'], ['1','2'])
