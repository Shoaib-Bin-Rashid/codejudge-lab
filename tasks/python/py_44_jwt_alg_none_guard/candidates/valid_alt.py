import base64, json
def validate_jwt_header(b64_header: str, allowed: set[str]) -> dict:
    raw = base64.urlsafe_b64decode(b64_header + '==='[:(4 - len(b64_header) % 4) % 4])
    obj = json.loads(raw.decode('utf-8'))
    if not isinstance(obj, dict) or obj.get('alg') not in allowed or str(obj.get('alg')).lower() == 'none':
        raise ValueError('invalid alg')
    return obj
