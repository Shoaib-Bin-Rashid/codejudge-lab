from __future__ import annotations


def deep_merge_config(base: dict, override: dict) -> dict:
    # Subtle bugs:
    # 1. Shallow copy of base/override leaks shared mutable references (mutating output corrupts inputs!)
    # 2. Mutates base[k] list in-place on __append__ via `.extend()`
    # 3. Treats {"__delete__": False} as truthy key presence deletion!
    res = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and "__delete__" in v:
            res.pop(k, None)
        elif isinstance(v, dict) and "__append__" in v:
            if k in res and isinstance(res[k], list):
                res[k].extend(v["__append__"])
            else:
                res[k] = v["__append__"]
        elif k in res and isinstance(res[k], dict) and isinstance(v, dict):
            res[k] = deep_merge_config(res[k], v)
        else:
            res[k] = v
    return res
