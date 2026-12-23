import math
def clamp(x: float, lo: float, hi: float) -> float:
    if any(math.isnan(v) for v in (x, lo, hi)) or lo > hi: raise ValueError('bad')
    return max(lo, min(hi, x))
