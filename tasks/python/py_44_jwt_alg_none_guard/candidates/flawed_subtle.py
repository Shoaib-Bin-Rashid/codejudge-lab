import base64, json
def validate_jwt_header(b64_header: str, allowed: set[str]) -> dict:
    hdr = json.loads(base64.urlsafe_b64decode(b64_header + '=='))
    if hdr.get('alg') == 'none': raise ValueError('none')
    return hdr
