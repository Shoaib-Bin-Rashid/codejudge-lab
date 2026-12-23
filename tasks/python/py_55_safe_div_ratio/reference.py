import math
def safe_ratio(num: float, den: float, default: float = 0.0) -> float:
    if den == 0 or not math.isfinite(num) or not math.isfinite(den): return default
    r = num / den
    return r if math.isfinite(r) else default
