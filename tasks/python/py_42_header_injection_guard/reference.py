def safe_header_value(val: str) -> str:
    if not isinstance(val, str) or any(c in val for c in ('\r', '\n', '\x00')):
        raise ValueError('header injection')
    return val.strip()
