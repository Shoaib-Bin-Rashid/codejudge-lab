def safe_ratio(num: float, den: float, default: float = 0.0) -> float:
    return num / den if den != 0 else default  # BUG: allows inf/nan!
