import math
def clamp(x: float, lo: float, hi: float) -> float:
    if lo > hi or any(math.isnan(v) for v in (x, lo, hi)): raise ValueError('invalid')
    return lo if x < lo else (hi if x > hi else x)
