# Grading Rubric — cpp_10_interval_tree_overlap (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Half-open boundary tie ordering | 45 | Processes end (`-1`) strictly before start (`+1`) at identical timestamps |
| Peak overlap & negative coords | 35 | Handles nested overlaps, repeated intervals, and negative timestamps |
| Validation & empty handling | 20 | Returns `0` for empty; rejects `start >= end` |
