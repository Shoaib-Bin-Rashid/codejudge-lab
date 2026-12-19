from __future__ import annotations
from pathlib import Path

def is_valid_skill_dir(d: Path) -> bool:
    md = d / 'SKILL.md'
    if not md.is_file():
        return False
    txt = md.read_text(encoding='utf-8')
    return ('name:' in txt) and ('description:' in txt)
