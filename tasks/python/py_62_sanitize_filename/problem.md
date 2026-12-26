# Cross-Platform Safe Filename Sanitizer

## Task
Reduce a user-supplied file name to a safe single path component. Inputs are ASCII and do not contain consecutive underscores.

Use only the Python standard library and define exactly this interface:

```python
def safe_filename(name: str) -> str
```

## Requirements
- Treat both `/` and `\` as path separators and keep only the last component, with surrounding whitespace removed. Directory parts, including `..`, are discarded.
- Replace every run of characters other than ASCII letters, digits, `.`, `_` and `-` with a single `_` (`my doc.txt` becomes `my_doc.txt`). Letter case is preserved.
- Remove `.` and `_` characters from the start and the end of the result.
- If nothing is left (for example for `..`), raise `ValueError`.
- Truncate the result to at most 128 characters. The result never contains a path separator.

## Examples
```python
safe_filename('my doc.txt')  # -> 'my_doc.txt'
safe_filename('../../etc/passwd')  # -> 'passwd'
safe_filename('Notes.MD')  # -> 'Notes.MD'
safe_filename('..')  # raises ValueError
```
