# Escape SQL LIKE Wildcards Safely

## Task
Escape a user-supplied search term so that it can be used inside a SQL `LIKE` pattern with `ESCAPE esc` and match literally. The default escape character is a single backslash.

Use only the Python standard library and define exactly this interface:

```python
def escape_like(term: str, esc: str = '\\') -> str
```

## Requirements
- `esc` must be exactly one character; otherwise raise `ValueError`.
- In the result, every occurrence in `term` of the escape character itself, of `%` and of `_` is preceded by `esc`. All other characters are copied unchanged.
- The escape character must be escaped too: with the default escape, the 3-character term `a\b` becomes the 4-character `a\\b`.

## Examples
```python
escape_like('100%')  # -> '100\\%'
escape_like('a_b')  # -> 'a\\_b'
escape_like('a\\b')  # -> 'a\\\\b'
escape_like('50%', '!')  # -> '50!%'
escape_like('x', 'ab')  # raises ValueError
```
