from __future__ import annotations

from copy import deepcopy


def _is_delete(val: object) -> bool:
    return isinstance(val, dict) and set(val.keys()) == {"__delete__"} and val["__delete__"] is True


def _is_append(val: object) -> bool:
    return isinstance(val, dict) and set(val.keys()) == {"__append__"} and isinstance(val["__append__"], list)


def deep_merge_config(base: dict, override: dict) -> dict:
    result = deepcopy(base)
    for k, ov in override.items():
        if _is_delete(ov):
            result.pop(k, None)
        elif _is_append(ov):
            items = deepcopy(ov["__append__"])
            if k in result and isinstance(result[k], list):
                result[k] = result[k] + items
            else:
                result[k] = items
        elif k in result and isinstance(result[k], dict) and isinstance(ov, dict):
            result[k] = deep_merge_config(result[k], ov)
        else:
            result[k] = deepcopy(ov)
    return result
