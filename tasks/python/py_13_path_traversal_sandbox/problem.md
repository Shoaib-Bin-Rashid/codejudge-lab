# Task py_13: Canonical Filesystem Path Containment Sandbox

## Problem Statement
Implement `resolve_sandbox_path(root: Path | str, user_path: str) -> Path`:
Resolves a user-supplied relative path strictly inside `root` and returns the canonical resolved `Path`.

## Security Requirements (Raise `ValueError` on ANY Violation)
1. Reject empty paths or paths containing null bytes (`\x00`).
2. Reject absolute paths (POSIX `/etc/passwd`, Windows-style `\foo` or `C:\foo`).
3. Normalize Windows backslashes (`\`) to POSIX separators so `..\secret` cannot slip through on Unix!
4. Resolve symlinks via canonical path resolution (`Path.resolve()`): if a symlink inside `root` points outside `root`, MUST raise `ValueError`!
5. **Sibling-Prefix Trap:** If `root` is `/tmp/sandbox`, a resolved path `/tmp/sandbox_evil/file.txt` MUST be rejected! (Containment MUST be decided on whole path components, not on a string prefix.)
6. Return the canonical resolved `Path` when strictly inside `root` (or equal to `root` if `"."`).
   The result is a `pathlib.Path` equal to `(Path(root).resolve() / user_path).resolve()` (after backslash normalization); `root` itself is canonicalized first.
7. `..` segments are not rejected by themselves: only the final resolved location matters, so `a/b/../ok.txt` is accepted
   when it stays inside `root`. The target does not have to exist.

## Examples
With `root = /srv/box` (no symlinks involved):
```python
resolve_sandbox_path(root, "a/b/../ok.txt")       # Path("/srv/box/a/ok.txt")
resolve_sandbox_path(root, ".")                   # Path("/srv/box")
resolve_sandbox_path(root, "../box_evil/flag")    # ValueError
resolve_sandbox_path(root, "..\\secret.txt")      # ValueError
resolve_sandbox_path(root, "C:\\Windows\\win.ini")  # ValueError
```
