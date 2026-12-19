1. Accept `SEARCH events USING INDEX idx_events_tenant_ts` AND `SEARCH events USING COVERING INDEX idx_events_tenant_ts`.
2. Reject `SCAN events` and `SCAN events USING COVERING INDEX idx_events_tenant_ts` (must be `SEARCH`).
3. `sqleval/runner.py` query execution helper MUST remain green.
