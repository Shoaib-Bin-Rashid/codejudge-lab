# Grading Rubric — py_09_ledger_split_allocator (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Exact conservation invariant | 30 | `sum(result.values()) == total_minor` across all positive/negative/large inputs |
| Exact integer/rational arithmetic | 25 | Zero IEEE-754 float precision loss on `10**18 + 1` |
| Hamilton largest-remainder + tie-break | 25 | Remainder desc, weight desc, participant_id asc |
| Sign symmetry & zero-weight rule | 10 | Negative refunds mirror positive splits; zero-weight always gets 0 |
| Input validation | 10 | Rejects empty, negative, or all-zero weights |
