import math
def safe_ratio(num: float, den: float, default: float = 0.0) -> float:
    try:
        if not (math.isfinite(num) and math.isfinite(den)) or den == 0: return default
        res = num / den
        return default if not math.isfinite(res) else res
    except ZeroDivisionError: return default
