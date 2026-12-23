from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
validate_port = _mod.validate_port
def test_80(): assert validate_port(80) == 80
def test_443_str(): assert validate_port('443') == 443
def test_1(): assert validate_port(1) == 1
def test_max(): assert validate_port(65535) == 65535
def test_bool_rejected():
    with pytest.raises(ValueError): validate_port(True)
def test_zero_rejected():
    with pytest.raises(ValueError): validate_port(0)
