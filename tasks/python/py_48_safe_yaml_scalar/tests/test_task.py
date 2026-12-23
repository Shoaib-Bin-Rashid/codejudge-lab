from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
parse_scalar = _mod.parse_scalar
def test_t(): assert parse_scalar('true') is True
def test_f(): assert parse_scalar('false') is False
def test_i(): assert parse_scalar('42') == 42
def test_s(): assert parse_scalar('abc') == 'abc'
def test_null(): assert parse_scalar('~') is None and parse_scalar('NULL') is None
def test_case_bool(): assert parse_scalar('True') is True
