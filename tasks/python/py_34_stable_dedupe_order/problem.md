# Order-Preserving Deduplication by Key

## Task
Remove duplicates from a sequence, where two items are duplicates when `key_fn` returns equal (hashable) keys for them. `key_fn` is optional and defaults to the identity function.

Use only the Python standard library and define exactly this interface:

```python
def dedupe_by(items, key_fn=lambda x: x) -> list
```

## Requirements
- For each key keep the first item that produced it and drop later ones.
- The result is a list in the order in which the kept items first appeared.
- An empty input returns `[]`.

## Examples
```python
dedupe_by([1, 1, 2, 1])  # -> [1, 2]
dedupe_by(['b', 'a', 'b'])  # -> ['b', 'a']
dedupe_by(['Foo', 'foo'], str.lower)  # -> ['Foo']
dedupe_by([{'id': 1, 'v': 'first'}, {'id': 1, 'v': 'second'}], lambda x: x['id'])  # -> [{'id': 1, 'v': 'first'}]
```
