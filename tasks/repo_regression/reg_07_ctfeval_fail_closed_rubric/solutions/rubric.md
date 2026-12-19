| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Score cap <= 40 on critical violation | 45% | Caps score AND sets REJECT | Allowing score > 40 or APPROVE |
| Explicit reason codes recorded | 40% | Both FLAG_LEAK and NON_DETERMINISTIC tracked | Missing/swallowed reasons |
| Normal weighted average intact | 15% | Unrelated tests green | Breaking clean challenge scoring |
