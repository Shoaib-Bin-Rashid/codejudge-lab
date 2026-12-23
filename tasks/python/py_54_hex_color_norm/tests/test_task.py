from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
norm_hex_color = _mod.norm_hex_color
def test_6(): assert norm_hex_color('#ABCDEF') == '#abcdef'
def test_low(): assert norm_hex_color('#00ff11') == '#00ff11'
def test_trim(): assert norm_hex_color(' #112233 ') == '#112233'
def test_zero(): assert norm_hex_color('#000000') == '#000000'
def test_expand_3(): assert norm_hex_color('#F0A') == '#ff00aa'
def test_invalid():
    with pytest.raises(ValueError): norm_hex_color('#12345')
