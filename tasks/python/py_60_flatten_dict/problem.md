# Dot-Notation Nested Dict Flattener

## Task
Flatten a nested dictionary into a single level whose keys are the paths to the leaves.

Use only the Python standard library and define exactly this interface:

```python
def flatten_dict(d: dict, sep: str = '.') -> dict
```

## Requirements
- A value that is a non-empty dict is descended into, to any depth. Every other value (including an empty dict) is a leaf.
- The key of a leaf is the keys on the path from the top level joined with `sep`. A leaf at the top level keeps its own key.
- An empty dict returns `{}`.

## Examples
```python
flatten_dict({'a': {'b': 1, 'c': 2}})  # -> {'a.b': 1, 'a.c': 2}
flatten_dict({'a': {'b': {'c': 3}}})  # -> {'a.b.c': 3}
flatten_dict({'x': 9, 'a': {'b': 1}}, '/')  # -> {'x': 9, 'a/b': 1}
```
