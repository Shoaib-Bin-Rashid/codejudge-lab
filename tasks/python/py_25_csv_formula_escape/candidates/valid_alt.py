TRIGGERS = {"=", "+", "-", "@", "\t", "\r"}
def sanitize_csv_cell(val: object) -> str:
    s = "" if val is None else str(val)
    idx = 0
    while idx < len(s) and s[idx] == " ":
        idx += 1
    return "'" + s if idx < len(s) and s[idx] in TRIGGERS else s
