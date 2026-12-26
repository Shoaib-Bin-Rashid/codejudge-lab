# Deterministic Top-K Word Frequency

## Task
Return the `k` most frequent words of a text with a deterministic order.

Use only the Python standard library and define exactly this interface:

```python
def top_k_words(text: str, k: int) -> list[tuple[str, int]]
```

## Requirements
- Convert the text to lower case. A word is a maximal run of the characters `a-z` and `0-9`; punctuation and whitespace separate words and are never part of a word.
- Return a list of `(word, count)` tuples sorted by count descending, and for equal counts by word ascending.
- Return at most `k` entries. `k == 0` or a text without words returns `[]`.
- `k < 0` raises `ValueError`.

## Examples
```python
top_k_words('hi, hi!', 1)  # -> [('hi', 2)]
top_k_words('z a z a', 2)  # -> [('a', 2), ('z', 2)]
top_k_words('Go go', 1)  # -> [('go', 2)]
top_k_words('a b', 0)  # -> []
```
