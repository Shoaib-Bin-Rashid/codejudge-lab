from __future__ import annotations
import shutil
from pathlib import Path
from skillinst.frontmatter import is_valid_skill_dir

def install_skills(src_root: Path, dst_root: Path) -> list[str]:
    dst_root.mkdir(parents=True, exist_ok=True)
    installed: list[str] = []
    for name in ('teamform', 'hard-review'):
        sdir = src_root / name
        if sdir.is_dir() and is_valid_skill_dir(sdir):
            shutil.copytree(sdir, dst_root / name)
            installed.append(name)
    return installed
