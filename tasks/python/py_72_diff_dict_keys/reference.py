def dict_diff(old: dict, new: dict) -> dict[str, set]:
    ok, nk = set(old), set(new)
    return {
        'added': nk - ok,
        'removed': ok - nk,
        'changed': {k for k in ok & nk if old[k] != new[k]},
    }
