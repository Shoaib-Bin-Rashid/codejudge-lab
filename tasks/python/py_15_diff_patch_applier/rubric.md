# Grading Rubric — py_15_diff_patch_applier (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Multi-hunk offset accuracy | 30 | Correctly tracks line-number deltas across multiple hunks |
| Strict context verification | 25 | Verifies `' '` context lines, not just `'-'` deletion lines |
| Atomicity & immutability | 25 | Never mutates `original`, even when a later hunk fails |
| Overlap & boundary validation | 20 | Rejects overlapping/out-of-order hunks, invalid prefixes, and handles empty-file insert |
