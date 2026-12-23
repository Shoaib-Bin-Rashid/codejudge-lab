def dict_diff(old: dict, new: dict) -> dict[str, set]:
    added = {k for k in new if k not in old}
    removed = {k for k in old if k not in new}
    changed = {k for k in old if k in new and old[k] != new[k]}
    return {'added': added, 'removed': removed, 'changed': changed}
