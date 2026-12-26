# Deterministic URL Slug Generator

## Task
Turn arbitrary text into a lower-case ASCII URL slug.

Use only the Python standard library and define exactly this interface:

```python
def slugify(text: str) -> str
```

## Requirements
- Apply Unicode NFKD normalisation and drop every non-ASCII character, so accented letters lose their accents.
- Convert to lower case.
- Replace every maximal run of characters other than `a-z` and `0-9` with a single `-`.
- Remove `-` from the start and the end. Text with no letters or digits gives the empty string.

## Examples
```python
slugify('Hello World')  # -> 'hello-world'
slugify('  Hello,   World!! ')  # -> 'hello-world'
slugify('Caf\u00e9 R\u00e9sum\u00e9')  # -> 'cafe-resume'
slugify('v2 0')  # -> 'v2-0'
```
