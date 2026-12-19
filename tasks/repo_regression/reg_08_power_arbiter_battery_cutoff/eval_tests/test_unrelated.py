from power.models import PowerInput
from power.arbiter import decide_power_state

def test_normal_priority_hierarchy():
    assert decide_power_state(PowerInput(True, 90, True, 20, False, True, True)) == (True, 'TIMED_AWAKE')
    assert decide_power_state(PowerInput(True, 90, True, 20, False, False, True)) == (True, 'SMART_AWAKE')
    assert decide_power_state(PowerInput(False, 90, True, 20, False, False, True)) == (False, 'IDLE')
