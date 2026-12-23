def split_cents(total: int, n: int) -> list[int]:
    base = total // n
    return [base] * n  # BUG: drops remainder cents!
