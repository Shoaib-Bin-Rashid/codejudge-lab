# Regression Task 04: Finding Retest State Machine Drops `REGRESSED` Transitions

In `retest_pkg/fsm.py`, once a security finding reaches `FIXED`, a later retest showing the vulnerability has
returned (`still_vulnerable=True`) is silently ignored, leaving the finding marked `FIXED`.
Fix the transition engine so:
- `OPEN` + `still_vulnerable=False` -> `FIXED`
- `OPEN` + `still_vulnerable=True` -> `STILL_VULNERABLE`
- `STILL_VULNERABLE` + `still_vulnerable=False` -> `FIXED`
- `FIXED` + `still_vulnerable=True` -> `REGRESSED`
- `REGRESSED` + `still_vulnerable=False` -> `FIXED`
- `REGRESSED` + `still_vulnerable=True` -> `REGRESSED`
