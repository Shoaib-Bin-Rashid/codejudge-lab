from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
parse_json_bounded = _mod.parse_json_bounded
def test_flat(): assert parse_json_bounded('{"a":1}', 2) == {'a': 1}
def test_list(): assert parse_json_bounded('[1,2]', 2) == [1, 2]
def test_scalar(): assert parse_json_bounded('42', 0) == 42
def test_bad_json():
    with pytest.raises(ValueError): parse_json_bounded('{bad', 5)
def test_deep_dict():
    with pytest.raises(ValueError): parse_json_bounded('{"a":{"b":{"c":1}}}', 2)
def test_deep_list():
    with pytest.raises(ValueError): parse_json_bounded('[[[1]]]', 2)
