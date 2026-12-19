# Regression Task 06: SQLite Query-Plan Checker False Rejection on Covering Indexes

`sqleval/plan_checker.py` verifies that an `EXPLAIN QUERY PLAN` output uses index `idx_events_tenant_ts`
to search table `events`. Modern SQLite emits `SEARCH events USING COVERING INDEX idx_events_tenant_ts`,
which the baseline substring check `'USING INDEX idx_events_tenant_ts'` falsely rejects. Fix `uses_index()`
to accept both `USING INDEX` and `USING COVERING INDEX` while still rejecting full table scans (`SCAN events`).
