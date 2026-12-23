import math
def percentile(vals: list[float], p: float) -> float:
    if not vals or p < 0 or p > 100: raise ValueError('bad')
    s = sorted(float(x) for x in vals)
    if p == 0.0: return s[0]
    k = max(1, math.ceil(p / 100.0 * len(s)))
    return s[k - 1]
