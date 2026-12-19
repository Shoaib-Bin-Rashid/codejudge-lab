def safe_csv_cell(val: str) -> str:
    stripped = val.lstrip(' \t\r\n')
    if stripped and stripped[0] in ('=', '+', '-', '@'):
        return "'" + val
    return val
