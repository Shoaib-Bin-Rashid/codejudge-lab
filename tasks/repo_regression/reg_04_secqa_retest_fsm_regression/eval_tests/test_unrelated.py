from retest_pkg.severity import severity_band
from retest_pkg.fsm import FindingState, apply_retest

def test_severity_and_initial_open_flow():
    assert severity_band(9.1) == 'CRITICAL'
    assert severity_band(7.5) == 'HIGH'
    st = FindingState('F-002')
    apply_retest(st, True)
    assert st.status == 'STILL_VULNERABLE'
