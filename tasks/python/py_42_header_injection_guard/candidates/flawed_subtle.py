def safe_header_value(val: str) -> str:
    return val.replace('\n', ' ')  # BUG: leaves \r and silently mutates instead of rejecting!
