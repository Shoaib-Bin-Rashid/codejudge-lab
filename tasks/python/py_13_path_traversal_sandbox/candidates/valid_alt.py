from __future__ import annotations

import os
from pathlib import Path


def resolve_sandbox_path(root: Path | str, user_path: str) -> Path:
    if not user_path or "\x00" in user_path:
        raise ValueError("Invalid path")
    cleaned = user_path.replace("\\", "/")
    if cleaned.startswith("/") or (len(cleaned) >= 2 and cleaned[1] == ":" and cleaned[0].isalpha()):
        raise ValueError("Absolute path rejected")

    real_root = os.path.realpath(str(root))
    real_target = os.path.realpath(os.path.join(real_root, cleaned))

    if os.path.commonpath([real_root, real_target]) != real_root:
        raise ValueError("Sandbox escape detected")
    return Path(real_target)
