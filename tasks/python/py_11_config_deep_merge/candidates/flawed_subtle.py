from __future__ import annotations


def deep_merge_config(base: dict, override: dict) -> dict:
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
