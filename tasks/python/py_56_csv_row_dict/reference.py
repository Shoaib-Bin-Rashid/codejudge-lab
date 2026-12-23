def zip_row(headers: list[str], values: list[str]) -> dict[str, str]:
    if len(headers) != len(values) or len(set(headers)) != len(headers): raise ValueError('mismatch or dup')
    return {h: v for h, v in zip(headers, values)}
