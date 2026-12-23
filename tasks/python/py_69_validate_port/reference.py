def validate_port(raw: object) -> int:
    if isinstance(raw, bool): raise ValueError('bool not port')
    try: p = int(raw)  # type: ignore[arg-type]
    except (TypeError, ValueError) as e: raise ValueError('bad port') from e
    if not (1 <= p <= 65535): raise ValueError('out of range')
    return p
