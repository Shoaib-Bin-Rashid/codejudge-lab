def zip_row(headers: list[str], values: list[str]) -> dict[str, str]:
    if len(headers) != len(values): raise ValueError('len')
    out = {}
    for h, v in zip(headers, values):
        if h in out: raise ValueError('dup')
        out[h] = v
    return out
