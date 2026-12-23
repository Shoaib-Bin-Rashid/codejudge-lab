def sma(vals: list[float], w: int) -> list[float]:
    return [round(sum(vals[i:i+w]) / w, 6) for i in range(len(vals) - w)]  # BUG: off-by-one omits last window!
