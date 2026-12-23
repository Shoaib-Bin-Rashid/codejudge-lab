import base64, json
def validate_jwt_header(b64_header: str, allowed: set[str]) -> dict:
    pad = '=' * (-len(b64_header) % 4)
    hdr = json.loads(base64.urlsafe_b64decode(b64_header + pad))
    alg = hdr.get('alg')
    if not isinstance(alg, str) or alg.lower() == 'none' or alg not in allowed:
        raise ValueError('disallowed alg')
    return hdr
