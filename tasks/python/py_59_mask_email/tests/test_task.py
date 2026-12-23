from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
mask_email = _mod.mask_email
def test_std(): assert mask_email('alice@example.com') == 'a***@example.com'
def test_long(): assert mask_email('shoaib@ruet.ac.bd') == 's***@ruet.ac.bd'
def test_has_at(): assert '@' in mask_email('bob@site.org')
def test_hide_rest(): assert 'ob' not in mask_email('bob@site.org')
def test_single_char_masked(): assert mask_email('a@example.com') == '*@example.com'
def test_bad_rejected():
    with pytest.raises(ValueError): mask_email('not-an-email')
