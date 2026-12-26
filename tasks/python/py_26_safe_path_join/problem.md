# Safe Sandbox Path Join

## Task
Join the relative path `rel` onto the directory `base` and return the result only if it stays inside `base`.

Use only the Python standard library and define exactly this interface:

```python
def safe_join(base: str, rel: str) -> str
```

## Requirements
- Resolve `base` to an absolute path with symbolic links resolved, join `rel`, and resolve the result the same way (`.` and `..` segments collapsed). Return that path as a `str`. The path does not have to exist.
- Raise `ValueError` if `rel` is empty, is an absolute path (for example `/etc/passwd`), or contains a NUL character (`\x00`).
- Raise `ValueError` if the resolved result is outside the resolved `base` (for example `rel = '../outside'`).
- `safe_join(base, './sub/f')` equals `str((pathlib.Path(base) / 'sub/f').resolve())`.

## Examples
```python
safe_join('/srv/app', 'a/b.txt')  # -> '/srv/app/a/b.txt'
safe_join('/srv/app', './sub/f')  # -> '/srv/app/sub/f'
safe_join('/srv/app', '../outside')  # raises ValueError
safe_join('/srv/app', '/etc/passwd')  # raises ValueError
```
