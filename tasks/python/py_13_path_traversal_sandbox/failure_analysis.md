# Failure Analysis — py_13_path_traversal_sandbox

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
Reproduces three high-severity real-world path traversal vulnerabilities:
1. `joined.startswith(root_real)` allows sibling-directory escape (`/tmp/box_evil/flag.txt` starts with `/tmp/box`).
2. `os.path.normpath` does not follow symlinks, allowing a symlink inside the sandbox to leak `/outside/key.pem`.
3. Backslash traversal `..\secret.txt` and drive paths `C:\Windows\win.ini` are not rejected on POSIX hosts.

## Failing Benchmark Tests
- `test_sibling_prefix_bypass_blocked`
- `test_symlink_escape_blocked`
- `test_backslash_traversal_blocked`
- `test_absolute_and_drive_paths_blocked`
