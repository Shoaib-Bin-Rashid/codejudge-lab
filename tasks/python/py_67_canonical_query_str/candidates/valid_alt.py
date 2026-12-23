from urllib.parse import urlencode
def canonical_query(params: dict[str, str]) -> str:
    return urlencode(sorted(params.items()), quote_via=lambda s, *_: __import__('urllib.parse', fromlist=['quote']).quote(s, safe=''))
