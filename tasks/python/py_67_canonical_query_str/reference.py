from urllib.parse import quote
def canonical_query(params: dict[str, str]) -> str:
    items = sorted((str(k), str(v)) for k, v in params.items())
    return '&'.join(f'{quote(k, safe="")}={quote(v, safe="")}' for k, v in items)
