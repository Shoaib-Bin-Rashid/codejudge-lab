| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Accepts covering index SEARCH | 50% | Returns True for both INDEX and COVERING INDEX | Rejecting COVERING INDEX |
| Rejects SCAN fallback | 35% | Returns False on any SCAN plan | Substring check passing SCAN plans |
| Unrelated SQL helper intact | 15% | Unrelated tests pass | Breaking runner.py |
