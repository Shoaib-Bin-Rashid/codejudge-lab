import os
import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
resolve_sandbox_path = mod.resolve_sandbox_path


def test_valid_nested_relative_path(tmp_path: Path):
    root = tmp_path / "box"
    (root / "docs").mkdir(parents=True)
    f = root / "docs" / "readme.txt"
    f.write_text("ok")
    assert resolve_sandbox_path(root, "docs/readme.txt") == f.resolve()


def test_dot_dot_traversal_blocked(tmp_path: Path):
    root = tmp_path / "box"
    root.mkdir()
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "../secret.txt")


def test_sibling_prefix_bypass_blocked(tmp_path: Path):
    root = tmp_path / "box"
    evil = tmp_path / "box_evil"
    root.mkdir()
    evil.mkdir()
    (evil / "flag.txt").write_text("secret")
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "../box_evil/flag.txt")


def test_symlink_escape_blocked(tmp_path: Path):
    root = tmp_path / "box"
    outside = tmp_path / "outside"
    root.mkdir()
    outside.mkdir()
    secret = outside / "key.pem"
    secret.write_text("PRIVATE")
    link = root / "link.pem"
    os.symlink(secret, link)
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "link.pem")


def test_backslash_traversal_blocked(tmp_path: Path):
    root = tmp_path / "box"
    root.mkdir()
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "..\\secret.txt")


def test_absolute_and_drive_paths_blocked(tmp_path: Path):
    root = tmp_path / "box"
    root.mkdir()
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "/etc/passwd")
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "C:\\Windows\\win.ini")


def test_null_byte_and_empty_blocked(tmp_path: Path):
    root = tmp_path / "box"
    root.mkdir()
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "")
    with pytest.raises(ValueError):
        resolve_sandbox_path(root, "file.txt\x00.png")


def test_internal_dot_dot_staying_inside_allowed(tmp_path: Path):
    root = tmp_path / "box"
    (root / "a" / "b").mkdir(parents=True)
    target = root / "a" / "ok.txt"
    target.write_text("hi")
    assert resolve_sandbox_path(root, "a/b/../ok.txt") == target.resolve()
