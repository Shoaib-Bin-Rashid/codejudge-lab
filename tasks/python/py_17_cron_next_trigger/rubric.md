# Grading Rubric — py_17_cron_next_trigger (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Vixie DOM/DOW OR semantics | 35 | Matches DOM OR DOW when both fields are restricted (not AND) |
| Leap-year rollover (`Feb 29`) | 30 | Finds next leap year cleanly without 366-day horizon truncation |
| Step/range/Sunday-7 parsing | 20 | Handles `*/n`, `a-b`, comma lists, and `0`/`7` Sunday equivalence |
| Impossible-date & syntax errors | 15 | Rejects `31 2` and out-of-range fields cleanly |
