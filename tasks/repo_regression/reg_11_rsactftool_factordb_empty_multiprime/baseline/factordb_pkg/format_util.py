def normalize_modulus(raw: str | int) -> int:
    if isinstance(raw, int):
        return raw
    s = raw.strip()
    return int(s, 16) if s.lower().startswith('0x') else int(s)
