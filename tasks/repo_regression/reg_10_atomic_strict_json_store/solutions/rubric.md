| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Strict RFC-8259 (`allow_nan=False`) | 45% | Raises `ValueError` on `NaN`/`Inf` | Emitting non-standard `NaN` JSON |
| Atomic write / no truncation on error | 40% | Prior file intact after failed write | Direct `open(path, 'w')` truncating good file |
| Clean round-trip intact | 15% | Unrelated tests pass | Breaking `load_config` |
