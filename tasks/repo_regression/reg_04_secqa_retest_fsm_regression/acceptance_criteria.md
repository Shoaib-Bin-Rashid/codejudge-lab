1. `OPEN -> FIXED -> REGRESSED -> FIXED` transition chain MUST preserve exact status at each step.
2. Regression count (`regression_events`) MUST increment when transitioning from `FIXED` to `REGRESSED`.
3. `retest_pkg/severity.py` CVSS severity banding MUST remain unchanged.
