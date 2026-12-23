from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
escape_like = _mod.escape_like
def test_plain(): assert escape_like('alice') == 'alice'
def test_pct(): assert escape_like('100%') == '100\\%'
def test_under(): assert escape_like('a_b') == 'a\\_b'
def test_empty(): assert escape_like('') == ''
def test_escape_char_itself(): assert escape_like('a\\b') == 'a\\\\b'
def test_bad_esc():
    with pytest.raises(ValueError): escape_like('x', 'ab')
