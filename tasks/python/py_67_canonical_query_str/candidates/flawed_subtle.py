def canonical_query(params: dict[str, str]) -> str:
    return '&'.join(f'{k}={v}' for k, v in params.items())  # BUG: unsorted & unescaped!
