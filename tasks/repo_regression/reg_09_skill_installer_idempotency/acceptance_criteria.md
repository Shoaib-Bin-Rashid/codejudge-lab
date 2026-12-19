1. Discover and install ALL valid skill subdirectories in `src_root` containing a valid `SKILL.md`.
2. Re-running `install_skills(src_root, dst_root)` MUST be idempotent (overwrite updated files cleanly, no `FileExistsError`).
3. Reject directories missing required `name:` or `description:` frontmatter keys.
