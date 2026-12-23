def sma(vals: list[float], w: int) -> list[float]:
    if w <= 0: raise ValueError('w')
    if w > len(vals): return []
    s = sum(vals[:w]); out = [round(s / w, 6)]
    for i in range(w, len(vals)):
        s += vals[i] - vals[i - w]; out.append(round(s / w, 6))
    return out
