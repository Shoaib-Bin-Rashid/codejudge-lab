# Failure Analysis — py_57_word_freq_tiebreak

## Defect in `candidates/flawed_subtle.py`
Words are produced by `split()`, so punctuation stays attached (`hi,` and `hi!` are different words), and `Counter.most_common` orders ties by first appearance rather than alphabetically.

## Exposing Input
- `top_k_words('hi, hi!', 1)`: reference `[('hi', 2)]`, flawed solution `[('hi,', 1)]`.
- `top_k_words('z a z a', 2)`: reference `[('a', 2), ('z', 2)]`, flawed solution `[('z', 2), ('a', 2)]`.

## Failing Benchmark Tests
- `test_punct`
- `test_tie_alpha`
