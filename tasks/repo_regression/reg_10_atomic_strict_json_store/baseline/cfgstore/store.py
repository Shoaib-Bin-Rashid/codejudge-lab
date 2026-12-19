from __future__ import annotations
import json
from pathlib import Path

def save_config(path: Path, data: dict) -> None:
    # BUG 1: open('w') truncates existing valid file before json.dump finishes
    # BUG 2: default allow_nan=True allows non-RFC-8259 NaN/Infinity
    with path.open('w', encoding='utf-8') as fh:
        json.dump(data, fh)
