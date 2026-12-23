def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    for s, e in intervals:
        if s > e: raise ValueError("inverted interval")
    valid = sorted((s, e) for s, e in intervals if s < e)
    out: list[tuple[int, int]] = []
    for s, e in valid:
        if not out or s > out[-1][1]:
            out.append((s, e))
        else:
            out[-1] = (out[-1][0], max(out[-1][1], e))
    return out
