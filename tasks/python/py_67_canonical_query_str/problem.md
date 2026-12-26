# Deterministic Canonical URL Query Builder

## Task
Build a canonical URL query string, for example as input to a request signature.

Use only the Python standard library and define exactly this interface:

```python
def canonical_query(params: dict[str, str]) -> str
```

## Requirements
- Order the parameters by key, ascending.
- Percent-encode every key and value. Only the unreserved characters `A-Z a-z 0-9 - . _ ~` are left as they are; a space becomes `%20` (not `+`) and `&` becomes `%26`.
- Join each pair as `key=value` and join the pairs with `&`.
- An empty dict returns the empty string.

## Examples
```python
canonical_query({'z': '1', 'a': '2'})  # -> 'a=2&z=1'
canonical_query({'q': 'a b&c'})  # -> 'q=a%20b%26c'
canonical_query({})  # -> ''
```
