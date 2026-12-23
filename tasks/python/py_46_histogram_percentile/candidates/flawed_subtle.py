def percentile(vals: list[float], p: float) -> float:
    s = sorted(vals)
    return float(s[int(p / 100.0 * (len(s) - 1))])  # BUG: linear index instead of nearest-rank & allows empty!
