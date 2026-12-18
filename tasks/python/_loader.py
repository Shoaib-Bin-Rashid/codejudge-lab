"""Shared dynamic module loader for Python evaluation tasks."""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path
from types import ModuleType


def load_implementation(task_dir: Path) -> ModuleType:
    variant = os.environ.get("CODEJUDGE_IMPL", "reference")
    mapping = {
        "reference": task_dir / "reference.py",
        "valid_alt": task_dir / "candidates" / "valid_alt.py",
        "flawed_subtle": task_dir / "candidates" / "flawed_subtle.py",
    }
    if variant not in mapping:
        raise ValueError(f"Unsupported CODEJUDGE_IMPL={variant!r}")
    target = mapping[variant]
    module_name = f"cj_{task_dir.name}_{variant}"
    spec = importlib.util.spec_from_file_location(module_name, target)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load {target}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = mod
    spec.loader.exec_module(mod)
    return mod
