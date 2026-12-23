def sanitize_csv_cell(val: object) -> str:
    s = "" if val is None else str(val)
    if s and s[0] in ("=", "+", "-", "@"):  # BUG: misses leading space + = and tab/CR!
        return "'" + s
    return s
