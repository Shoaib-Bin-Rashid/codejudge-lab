# Regression Task 08: Battery Safety Cutoff Violated Under Always-Awake Mode

`power/arbiter.py` resolves whether the system should hold a sleep-prevention assertion. Currently,
`always_awake=True` returns `keep_awake=True` BEFORE checking `battery_safety_cutoff` when running on battery
(`on_ac=False`), risking deep battery drain. Fix `decide_power_state()` so when `on_ac=False` AND
`cutoff_enabled=True` AND `battery_pct <= cutoff_pct`, `keep_awake` is ALWAYS `False` (reason `'BATTERY_CUTOFF'`),
overriding Always Awake, Timed Awake, and Smart Awake. When plugged into AC (`on_ac=True`), cutoff MUST NOT trigger.
