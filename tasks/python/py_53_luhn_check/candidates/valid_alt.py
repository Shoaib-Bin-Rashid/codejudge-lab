def is_valid_luhn(num: str) -> bool:
    digits = [int(c) for c in num if c.isdigit()]
    if any(c not in '0123456789 -' for c in num) or len(digits) < 2: return False
    evens = digits[-1::-2]
    odds = [((d * 2) - 9 if d * 2 > 9 else d * 2) for d in digits[-2::-2]]
    return (sum(evens) + sum(odds)) % 10 == 0
