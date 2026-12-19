from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class Rule:
    cidr: str
    action: str
