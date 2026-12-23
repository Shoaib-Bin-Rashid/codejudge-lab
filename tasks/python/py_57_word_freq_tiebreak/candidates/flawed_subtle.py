from collections import Counter
def top_k_words(text: str, k: int) -> list[tuple[str, int]]:
    return Counter(text.lower().split()).most_common(k)  # BUG: keeps punct & non-alpha tiebreak!
