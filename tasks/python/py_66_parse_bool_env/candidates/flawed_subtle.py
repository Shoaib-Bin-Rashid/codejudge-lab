def parse_bool(raw: str | None, default: bool = False) -> bool:
    return bool(raw) if raw is not None else default  # BUG: 'false' -> True!
