from __future__ import annotations

import copy


def _merge_node(a: dict, b: dict) -> dict:
    out: dict = {}
    keys = list(a.keys()) + [k for k in b.keys() if k not in a]
    for k in keys:
        if k not in b:
            out[k] = copy.deepcopy(a[k])
            continue
        bv = b[k]
        if isinstance(bv, dict) and len(bv) == 1 and bv.get("__delete__") is True:
            continue
        if isinstance(bv, dict) and len(bv) == 1 and isinstance(bv.get("__append__"), list):
            base_list = copy.deepcopy(a[k]) if (k in a and isinstance(a[k], list)) else []
            out[k] = base_list + copy.deepcopy(bv["__append__"])
            continue
        if k in a and isinstance(a[k], dict) and isinstance(bv, dict):
            out[k] = _merge_node(a[k], bv)
        else:
            out[k] = copy.deepcopy(bv)
    return out


def deep_merge_config(base: dict, override: dict) -> dict:
    return _merge_node(base, override)
