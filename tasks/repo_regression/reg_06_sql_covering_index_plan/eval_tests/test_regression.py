from sqleval.runner import explain_plan
from sqleval.plan_checker import uses_index

def test_accepts_sqlite_covering_index_search():
    setup = 'CREATE TABLE events(tenant_id TEXT, created_at INT); CREATE INDEX idx_events_tenant_ts ON events(tenant_id, created_at);'
    plan = explain_plan(setup, "SELECT created_at FROM events WHERE tenant_id='t1' AND created_at > 10")
    assert uses_index(plan, 'events', 'idx_events_tenant_ts') is True

def test_rejects_full_scan_even_with_covering_index():
    assert uses_index('SCAN events USING COVERING INDEX idx_events_tenant_ts', 'events', 'idx_events_tenant_ts') is False
    assert uses_index('SCAN events', 'events', 'idx_events_tenant_ts') is False
