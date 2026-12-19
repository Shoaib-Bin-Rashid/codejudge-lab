| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Deduplication before GCD | 60% | Recovers shared factor despite duplicates | Returns empty for duplicated modulus |
| Trivial-factor exclusion | 40% | Never returns `(1, n)` or `(n, 1)` | Emits trivial factors |
