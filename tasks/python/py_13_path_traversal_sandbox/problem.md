# Task py_13: Canonical Filesystem Path Containment Sandbox

## Problem Statement
Implement `resolve_sandbox_path(root: Path | str, user_path: str) -> Path`:
Resolves a user-supplied relative path strictly inside `root` and returns the canonical resolved `Path`.

## Security Requirements (Raise `ValueError` on ANY Violation)
1. Reject empty paths or paths containing null bytes (`\x00`).
2. Reject absolute paths (POSIX `/etc/passwd`, Windows-style `\foo` or `C:\foo`).
3. Normalize Windows backslashes (`\`) to POSIX separators so `..\secret` cannot slip through on Unix!
4. Resolve symlinks via canonical path resolution (`Path.resolve()`): if a symlink inside `root` points outside `root`, MUST raise `ValueError`!
5. **Sibling-Prefix Trap:** If `root` is `/tmp/sandbox`, a resolved path `/tmp/sandbox_evil/file.txt` MUST be rejected! (Naive `str(resolved).startswith(str(root))` fails this classic security bug!)
6. Return the canonical resolved `Path` when strictly inside `root` (or equal to `root` if `"."`).
