# Grading Rubric — py_13_path_traversal_sandbox (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Sibling-prefix bypass immunity | 30 | Uses `Path.relative_to` / `os.path.commonpath`, never raw `startswith` |
| Symlink canonicalization | 30 | Resolves symlinks before containment check |
| Cross-platform separator & absolute guard | 25 | Normalizes `\` and rejects POSIX `/...` and Windows `C:\...` |
| Null-byte & empty rejection | 15 | Rejects empty string and embedded `\x00` |
