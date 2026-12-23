def chunk_list(items: list, size: int) -> list[list]:
    if size <= 0: raise ValueError('size')
    out, cur = [], []
    for x in items:
        cur.append(x)
        if len(cur) == size: out.append(cur); cur = []
    if cur: out.append(cur)
    return out
