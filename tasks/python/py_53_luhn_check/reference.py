def is_valid_luhn(num: str) -> bool:
    clean = num.replace(' ', '').replace('-', '')
    if not clean.isdigit() or len(clean) < 2: return False
    total = 0
    for i, ch in enumerate(reversed(clean)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9: d -= 9
        total += d
    return total % 10 == 0
