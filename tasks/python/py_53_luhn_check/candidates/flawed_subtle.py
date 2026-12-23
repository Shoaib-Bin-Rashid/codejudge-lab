def is_valid_luhn(num: str) -> bool:
    return num.replace(' ', '').isdigit() and sum(int(c) for c in num if c.isdigit()) % 10 == 0  # BUG: skips doubling!
