# Canonical Tag Set Normalizer

## Task
Normalise a list of user-entered tags into a canonical list.

Use only the Python standard library and define exactly this interface:

```python
def normalize_tags(tags: list[str]) -> list[str]
```

## Requirements
- Strip surrounding whitespace from each tag and convert it to lower case.
- Drop tags that are empty after stripping.
- Remove duplicates (after normalisation) and return the tags sorted ascending.

## Examples
```python
normalize_tags([' Sec ', 'sec'])  # -> ['sec']
normalize_tags(['', '  ', 'qa'])  # -> ['qa']
normalize_tags(['b', 'a', 'b'])  # -> ['a', 'b']
```
