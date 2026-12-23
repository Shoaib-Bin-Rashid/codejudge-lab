from decimal import Decimal, InvalidOperation
def dollars_to_cents(raw: str) -> int:
    if not isinstance(raw, str) or not raw.strip(): raise ValueError('empty')
    try:
        d = Decimal(raw.strip())
    except InvalidOperation as e:
        raise ValueError('bad decimal') from e
    if not d.is_finite() or d.as_tuple().exponent < -2:
        raise ValueError('sub-cent precision')
    return int(d * 100)
