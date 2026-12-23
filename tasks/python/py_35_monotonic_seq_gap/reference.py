def find_gaps(seq: list[int]) -> list[int]:
    if not seq: return []
    s = sorted(set(seq))
    if s[0] < 0: raise ValueError('negative seq')
    present = set(s)
    return [x for x in range(s[0], s[-1] + 1) if x not in present]
