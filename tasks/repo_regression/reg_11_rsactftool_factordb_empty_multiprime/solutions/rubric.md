| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| None/empty guard | 35% | Returns `[]` without raising | Raises IndexError/TypeError |
| Multi-prime preservation | 35% | Preserves all factors when `prod == n` | Truncates to 2 factors |
| Product validation | 30% | Rejects invalid/trivial factors | Accepts wrong product or `[n]` |
