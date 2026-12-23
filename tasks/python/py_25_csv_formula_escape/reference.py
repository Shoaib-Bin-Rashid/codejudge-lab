def sanitize_csv_cell(val: object) -> str:
    s = "" if val is None else str(val)
    stripped = s.lstrip(" ")
    if stripped and stripped[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + s
    return s
