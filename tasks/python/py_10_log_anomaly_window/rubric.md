# Grading Rubric — py_10_log_anomaly_window (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Out-of-order ingestion handling | 30 | Produces identical results regardless of input arrival order |
| Exact inclusive window width `[t-w+1, t]` | 30 | Window of width `w` spans exactly `w` integer seconds, not `w+1` |
| Same-timestamp batching & deduplication | 25 | Counts all events at timestamp `t` together and emits `t` at most once |
| Level filtering & validation | 15 | Exact `"ERROR"` match; validates positive window/threshold |
