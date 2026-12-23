from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
safe_header_value = _mod.safe_header_value
def test_ok(): assert safe_header_value('application/json') == 'application/json'
def test_trim(): assert safe_header_value(' ok ') == 'ok'
def test_empty(): assert safe_header_value('') == ''
def test_num_str(): assert safe_header_value('123') == '123'
def test_cr_rejected():
    with pytest.raises(ValueError): safe_header_value('ok\rX-Evil: 1')
def test_lf_rejected():
    with pytest.raises(ValueError): safe_header_value('ok\nX-Evil: 1')
