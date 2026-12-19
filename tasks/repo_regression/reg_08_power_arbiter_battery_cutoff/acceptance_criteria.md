1. `on_ac=False`, `cutoff_enabled=True`, `battery_pct <= cutoff_pct` MUST return `keep_awake=False, reason='BATTERY_CUTOFF'` even when `always_awake=True` or `timed_active=True`.
2. `on_ac=True` with low battery MUST NOT trigger battery cutoff.
3. Normal priority order (`ALWAYS_AWAKE > TIMED_AWAKE > SMART_AWAKE > IDLE`) MUST remain intact.
