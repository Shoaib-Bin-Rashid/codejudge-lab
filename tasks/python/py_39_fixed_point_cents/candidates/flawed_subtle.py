def dollars_to_cents(raw: str) -> int:
    return int(float(raw) * 100)  # BUG: float(19.99)*100 == 1998.9999 -> 1998!
