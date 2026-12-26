from __future__ import annotations
import json
from pathlib import Path

def save_config(path: Path, data: dict) -> None:
    with path.open('w', encoding='utf-8') as fh:
        json.dump(data, fh)
