def sma(vals: list[float], w: int) -> list[float]:
    if w <= 0: raise ValueError('window')
    if len(vals) < w: return []
    return [round(sum(vals[i:i+w]) / w, 6) for i in range(len(vals) - w + 1)]
