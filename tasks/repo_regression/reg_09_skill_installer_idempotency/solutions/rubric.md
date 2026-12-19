| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Dynamic skill discovery | 45% | Installs all valid skills in `src_root` | Hardcoded subset missing skills |
| Idempotent re-run | 40% | Succeeds cleanly on repeat calls & updates contents | `FileExistsError` or skipping stale files |
| Frontmatter validator intact | 15% | Unrelated tests pass | Installing invalid SKILL.md |
