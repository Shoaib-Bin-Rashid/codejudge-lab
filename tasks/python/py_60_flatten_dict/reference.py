def flatten_dict(d: dict, sep: str = '.', _p: str = '') -> dict:
    out = {}
    for k, v in d.items():
        nk = f'{_p}{sep}{k}' if _p else str(k)
        if isinstance(v, dict) and v: out.update(flatten_dict(v, sep, nk))
        else: out[nk] = v
    return out
