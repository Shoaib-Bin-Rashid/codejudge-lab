# Grading Rubric — py_03_interval_merger_acl (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Explicit deny dominance | 30 | Any port covered by DENY is excluded regardless of input order |
| Boundary subtraction accuracy | 30 | Left, right, middle, and full-cover subtractions have zero off-by-one port leaks |
| Adjacent interval coalescing | 20 | Contiguous ranges `(a, b)` and `(b+1, c)` coalesce cleanly |
| Boundary validation | 20 | Enforces valid action names and `[0, 65535]` inclusive bounds |
