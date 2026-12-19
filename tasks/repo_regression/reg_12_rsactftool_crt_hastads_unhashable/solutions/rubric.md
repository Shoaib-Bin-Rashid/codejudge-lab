| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Hashable/direct product | 40% | Works on mutable `list` inputs | Raises `TypeError: unhashable` |
| Input length validation | 30% | Raises `ValueError` on empty/mismatch | Raises `IndexError` or returns 0 |
| Hastad recovery | 30% | Recovers exact integer cube root | Fails on valid 3-ciphertext input |
