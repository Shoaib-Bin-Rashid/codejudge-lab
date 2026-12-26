# Case-Insensitive HTTP Header Lookup

## Task
Look up an HTTP header by name. Header names are case-insensitive.

Use only the Python standard library and define exactly this interface:

```python
def get_header(headers: dict[str, str], name: str) -> str | None
```

## Requirements
- A stored key matches `name` when the two are equal after removing surrounding whitespace and converting to lower case.
- Return the value of the matching header, or `None` when there is no match (including an empty dict).
- Inputs contain at most one key that matches a given name.

## Examples
```python
get_header({'Content-Type': 'json'}, 'content-type')  # -> 'json'
get_header({'X-Key ': 'v'}, ' x-key')  # -> 'v'
get_header({'Host': 'a'}, 'X')  # -> None
```
