from __future__ import annotations

import os
from pathlib import Path


def resolve_sandbox_path(root: Path | str, user_path: str) -> Path:
    # Classic real-world CVEs combined:
    # 1. Uses `startswith(root_real)` without trailing separator -> sibling prefix bypass
    # 2. Uses `os.path.normpath` instead of `realpath` -> symlink escape
    # 3. Ignores Windows backslashes on POSIX -> `..\\secret.txt` bypass
    if not user_path or "\x00" in user_path or user_path.startswith("/"):
        raise ValueError("invalid")
    root_real = os.path.realpath(str(root))
    joined = os.path.normpath(os.path.join(root_real, user_path))
    if not joined.startswith(root_real):
        raise ValueError("escape")
    return Path(joined)
