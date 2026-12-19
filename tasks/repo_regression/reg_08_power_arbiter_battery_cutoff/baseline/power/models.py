from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class PowerInput:
    on_ac: bool
    battery_pct: int
    cutoff_enabled: bool
    cutoff_pct: int
    always_awake: bool
    timed_active: bool
    smart_ac_only: bool
