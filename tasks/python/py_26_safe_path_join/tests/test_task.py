from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
safe_join = _mod.safe_join
def test_ok(tmp_path): assert safe_join(str(tmp_path), "a/b.txt").endswith("a/b.txt")
def test_nested(tmp_path): assert safe_join(str(tmp_path), "x/y").startswith(str(tmp_path.resolve()))
def test_abs_rejected(tmp_path):
    with pytest.raises(ValueError): safe_join(str(tmp_path), "/etc/passwd")
def test_dot_ok(tmp_path): assert safe_join(str(tmp_path), "./sub/f") == str((tmp_path / "sub/f").resolve())
def test_traversal_rejected(tmp_path):
    with pytest.raises(ValueError): safe_join(str(tmp_path), "../outside")
def test_null_byte_rejected(tmp_path):
    with pytest.raises(ValueError): safe_join(str(tmp_path), "a\x00b")
