from retest_pkg.fsm import FindingState, apply_retest

def test_fixed_to_regressed_and_recovery():
    st = FindingState('F-001')
    apply_retest(st, False)
    assert st.status == 'FIXED'
    apply_retest(st, True)
    assert st.status == 'REGRESSED'
    assert st.regression_events == 1
    apply_retest(st, True)
    assert st.status == 'REGRESSED'
    assert st.regression_events == 1
    apply_retest(st, False)
    assert st.status == 'FIXED'
