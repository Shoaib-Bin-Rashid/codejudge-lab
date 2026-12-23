import math
def percentile(vals: list[float], p: float) -> float:
    if not vals or not (0.0 <= p <= 100.0): raise ValueError('invalid')
    s = sorted(vals)
    if p == 0: return float(s[0])
    idx = math.ceil((p / 100.0) * len(s)) - 1
    return float(s[max(0, min(len(s) - 1, idx))])
