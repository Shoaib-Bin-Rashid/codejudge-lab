def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if any(s > e for s, e in intervals):
        raise ValueError("invalid")
    pts = sorted((s, e) for s, e in intervals if s != e)
    if not pts:
        return []
    res = [pts[0]]
    for s, e in pts[1:]:
        ps, pe = res[-1]
        if s <= pe:
            res[-1] = (ps, e if e > pe else pe)
        else:
            res.append((s, e))
    return res
