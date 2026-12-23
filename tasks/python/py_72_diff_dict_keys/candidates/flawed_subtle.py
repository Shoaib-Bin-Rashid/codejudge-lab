def dict_diff(old: dict, new: dict) -> dict[str, set]:
    return {'added': set(new) - set(old), 'removed': set(old) - set(new), 'changed': set()}  # BUG: ignores value changes!
