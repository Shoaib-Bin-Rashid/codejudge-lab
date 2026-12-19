| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Exact zero std on constant arrays | 45% | `std == 0.0` for constant non-dyadic floats | Non-zero float drift |
| Preserves genuine small variance | 40% | `[0.5, 0.5+1e-7]` yields `std > 0` | Truncating/rounding `std` to fixed decimals |
| Unrelated Brier/validation intact | 15% | All unrelated tests pass | Breaking `pkg/metrics.py` |
