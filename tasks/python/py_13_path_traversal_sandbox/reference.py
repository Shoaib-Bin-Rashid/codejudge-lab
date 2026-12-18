from __future__ import annotations

import re
from pathlib import Path

_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def resolve_sandbox_path(root: Path | str, user_path: str) -> Path:
    if not isinstance(user_path, str) or not user_path or "\x00" in user_path:
        raise ValueError("Invalid or empty path")

    normalized = user_path.replace("\\", "/")
    if normalized.startswith("/") or _DRIVE_RE.match(normalized):
        raise ValueError("Absolute paths are forbidden")

    root_real = Path(root).resolve()
    candidate = (root_real / normalized).resolve()

    try:
        candidate.relative_to(root_real)
    except ValueError as exc:
        raise ValueError(f"Path escapes sandbox root: {user_path!r}") from exc

    return candidate
