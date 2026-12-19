| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| True UTC instant comparison | 45% | Parses ISO-8601 offsets into UTC epoch/datetime | Lexicographic string comparison |
| Tombstone dominance on tie | 40% | `deleted=True` wins over live row at identical instant | Resurrecting tombstones on tie |
| Wallet minor-unit sum intact | 15% | Unrelated tests pass | Float arithmetic drift |
