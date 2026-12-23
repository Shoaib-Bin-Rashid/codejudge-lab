import re
def top_k_words(text: str, k: int) -> list[tuple[str, int]]:
    if k < 0: raise ValueError('k')
    freq = {}
    for w in re.findall(r'[a-z0-9]+', text.lower()): freq[w] = freq.get(w, 0) + 1
    return sorted(freq.items(), key=lambda p: (-p[1], p[0]))[:k]
