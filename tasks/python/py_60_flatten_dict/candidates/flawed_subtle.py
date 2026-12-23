def flatten_dict(d: dict, sep: str = '.') -> dict:
    return {f'{k}{sep}{sk}': sv for k, v in d.items() if isinstance(v, dict) for sk, sv in v.items()}  # BUG: drops top-level scalars & >2 levels!
