def safe_header_value(val: str) -> str:
    if not isinstance(val, str):
        raise ValueError('bad type')
    for bad in ('\r', '\n', '\x00'):
        if bad in val: raise ValueError('forbidden char')
    return val.strip()
