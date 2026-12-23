from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
parse_env = _mod.parse_env
def test_basic(): assert parse_env('A=1\nB=two') == {'A':'1','B':'two'}
def test_comments(): assert parse_env('# c\nA=1') == {'A':'1'}
def test_empty(): assert parse_env('') == {}
def test_val_eq(): assert parse_env('URL=a=b') == {'URL':'a=b'}
def test_quoted(): assert parse_env('K="hello world"') == {'K':'hello world'}
def test_bad_line_raises():
    with pytest.raises(ValueError): parse_env('BROKEN_LINE')
