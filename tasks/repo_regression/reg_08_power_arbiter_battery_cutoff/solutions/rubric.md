| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Battery cutoff overrides all awake modes | 55% | Exact `<= cutoff_pct` on battery forces `keep_awake=False` | Draining battery under Always/Timed Awake |
| AC power exempt from cutoff | 30% | Plugged-in Mac keeps awake even at low % | Triggering cutoff while charging on AC |
| Priority order intact | 15% | Unrelated tests pass | Breaking Timed/Smart precedence |
