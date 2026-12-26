# Bounded-Depth JSON Parser

## Task
Parse a JSON document and reject documents that are nested too deeply.

Use only the Python standard library and define exactly this interface:

```python
def parse_json_bounded(raw: str, max_depth: int = 8)
```

## Requirements
- Return the parsed value (same types as `json.loads`).
- Depth is defined as: a scalar has depth 0; an object or array has depth 1 + the largest depth of its values (an empty object or array has depth 1).
- If the depth of the document is greater than `max_depth`, raise `ValueError`. A scalar is accepted with `max_depth = 0`.
- Invalid JSON raises `ValueError` (`json.JSONDecodeError` is a subclass and is acceptable).

## Examples
```python
parse_json_bounded('{"a": 1}', 2)  # -> {'a': 1}
parse_json_bounded('42', 0)  # -> 42
parse_json_bounded('[[[1]]]', 2)  # raises ValueError
parse_json_bounded('[[[1]]]', 3)  # -> [[[1]]]
```
