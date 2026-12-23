import re
from collections import Counter
def top_k_words(text: str, k: int) -> list[tuple[str, int]]:
    if k < 0: raise ValueError('k')
    cnt = Counter(re.findall(r'[a-z0-9]+', text.lower()))
    return sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
