def flatten_dict(d: dict, sep: str = '.') -> dict:
    res = {}
    stack = [('', d)]
    while stack:
        pre, cur = stack.pop()
        for k, v in cur.items():
            nk = f'{pre}{sep}{k}' if pre else str(k)
            if isinstance(v, dict) and v: stack.append((nk, v))
            else: res[nk] = v
    return res
