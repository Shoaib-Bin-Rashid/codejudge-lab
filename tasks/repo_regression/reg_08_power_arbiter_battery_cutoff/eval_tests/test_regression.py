from power.models import PowerInput
from power.arbiter import decide_power_state

def test_battery_cutoff_overrides_always_awake_on_battery():
    st = PowerInput(on_ac=False, battery_pct=20, cutoff_enabled=True, cutoff_pct=20, always_awake=True, timed_active=True, smart_ac_only=True)
    assert decide_power_state(st) == (False, 'BATTERY_CUTOFF')

def test_ac_power_exempt_from_battery_cutoff():
    st = PowerInput(on_ac=True, battery_pct=15, cutoff_enabled=True, cutoff_pct=20, always_awake=True, timed_active=False, smart_ac_only=True)
    assert decide_power_state(st) == (True, 'ALWAYS_AWAKE')
