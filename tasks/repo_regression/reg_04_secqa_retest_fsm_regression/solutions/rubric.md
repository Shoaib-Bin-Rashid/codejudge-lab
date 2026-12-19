| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| `FIXED -> REGRESSED` transition | 50% | Moves to `REGRESSED` and increments counter | Staying `FIXED` or reverting to `OPEN` |
| `REGRESSED -> FIXED` recovery | 35% | Recovers cleanly on clean retest | Permanent sticky `REGRESSED` |
| Unrelated severity banding intact | 15% | Unrelated tests pass | Breaking `severity.py` |
