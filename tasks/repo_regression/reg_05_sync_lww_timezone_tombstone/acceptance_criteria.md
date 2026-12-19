1. `2026-06-01T05:00:00Z` MUST win over `2026-06-01T10:00:00+06:00` (which is `04:00:00Z`).
2. At identical UTC instants (`2026-06-01T12:00:00+06:00` vs `2026-06-01T06:00:00Z`), `deleted=True` MUST win.
3. `sync_pkg/ledger.py` integer minor-unit wallet sums MUST remain unchanged.
