def find_gaps(seq: list[int]) -> list[int]:
    if not seq: return []
    lo, hi = min(seq), max(seq)
    if lo < 0: raise ValueError('negative')
    have = set(seq)
    out = []
    for n in range(lo, hi):
        if n not in have: out.append(n)
    return out
