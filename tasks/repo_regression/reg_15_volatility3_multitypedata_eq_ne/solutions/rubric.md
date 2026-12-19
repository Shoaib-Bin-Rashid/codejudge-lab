| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Correct bytes equality | 50% | Compares `bytes.__eq__` + metadata | Compares `super()` proxies |
| Consistent `__ne__` | 50% | `a != b` is exact negation of `a == b` | C `bytes.__ne__` ignores metadata |
