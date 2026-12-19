from __future__ import annotations
from power.models import PowerInput

def decide_power_state(inp: PowerInput) -> tuple[bool, str]:
    # BUG: always_awake checked BEFORE battery safety cutoff
    if inp.always_awake:
        return True, 'ALWAYS_AWAKE'
    if not inp.on_ac and inp.cutoff_enabled and inp.battery_pct <= inp.cutoff_pct:
        return False, 'BATTERY_CUTOFF'
    if inp.timed_active:
        return True, 'TIMED_AWAKE'
    if inp.smart_ac_only and inp.on_ac:
        return True, 'SMART_AWAKE'
    return False, 'IDLE'
