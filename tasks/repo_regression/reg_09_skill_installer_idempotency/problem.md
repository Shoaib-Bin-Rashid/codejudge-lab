# Regression Task 09: Non-Idempotent Skill Installer Fails on Re-Run & Skips New Skills

`skillinst/installer.py` copies valid skill directories from `src_root` into `dst_root`. Currently it hardcodes
only 2 skill names and uses `shutil.copytree()` without `dirs_exist_ok=True`, crashing with `FileExistsError`
on idempotent re-installs and skipping newly added skills present in `src_root`.
