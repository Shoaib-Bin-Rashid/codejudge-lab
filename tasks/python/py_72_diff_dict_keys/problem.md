# Flat Dict Change Detector

## Task
Compare two flat dictionaries and report which keys were added, removed or changed.

Use only the Python standard library and define exactly this interface:

```python
def dict_diff(old: dict, new: dict) -> dict[str, set]
```

## Requirements
- Return a dict with exactly the keys `'added'`, `'removed'` and `'changed'`, each mapping to a `set` of keys (empty sets when nothing applies).
- `added`: keys in `new` but not in `old`. `removed`: keys in `old` but not in `new`.
- `changed`: keys in both whose values differ under Python `!=`. Consequently `0` and `False` count as equal, while `None` and `0` count as changed.

## Examples
```python
dict_diff({'a': 1, 'b': 2}, {'a': 2, 'c': 3})  # -> {'added': {'c'}, 'removed': {'b'}, 'changed': {'a'}}
dict_diff({'a': 0}, {'a': False})  # -> {'added': set(), 'removed': set(), 'changed': set()}
dict_diff({'a': None}, {'a': 0})  # -> {'added': set(), 'removed': set(), 'changed': {'a'}}
```
