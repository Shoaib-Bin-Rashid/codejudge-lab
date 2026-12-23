def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    pts = sorted(intervals)
    out = []
    for s, e in pts:
        if not out or s >= out[-1][1]:  # BUG: misses adjacent [1,3],[3,5] and empty [2,2] and inverted!
            out.append((s, e))
        else:
            out[-1] = (out[-1][0], max(out[-1][1], e))
    return out
