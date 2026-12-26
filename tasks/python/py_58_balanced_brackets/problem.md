# Balanced Bracket Sequence Checker

## Task
Check whether the brackets `()`, `[]` and `{}` in a string are balanced and correctly nested.

Use only the Python standard library and define exactly this interface:

```python
def is_balanced(s: str) -> bool
```

## Requirements
- Characters other than the six bracket characters are ignored.
- Every closing bracket must match the most recent opening bracket that is still open; a closing bracket with nothing open, or of the wrong kind, makes the string unbalanced (`)(` and `([)]` are unbalanced).
- At the end no bracket may remain open. The empty string is balanced.
- The return value is the `bool` `True` or `False`.

## Examples
```python
is_balanced('([{}])')  # -> True
is_balanced('a+(b*c)')  # -> True
is_balanced(')(')  # -> False
is_balanced('([)]')  # -> False
```
