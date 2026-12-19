from sqleval.runner import explain_plan
from sqleval.plan_checker import uses_index

def test_standard_non_covering_index_search_passes():
    plan = 'SEARCH events USING INDEX idx_events_tenant_ts (tenant_id=?)'
    assert uses_index(plan, 'events', 'idx_events_tenant_ts') is True
    assert 'SCAN' in explain_plan('CREATE TABLE t(a INT);', 'SELECT a FROM t')
