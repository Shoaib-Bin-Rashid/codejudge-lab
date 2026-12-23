import hashlib, hmac
def verify_webhook_sig(secret: bytes, payload: bytes, sig_hex: str) -> bool:
    if not isinstance(secret, bytes) or not isinstance(payload, bytes) or not isinstance(sig_hex, str):
        return False
    token = sig_hex[7:] if sig_hex.startswith("sha256=") else sig_hex
    if len(token) != 64:
        return False
    expected = hmac.new(secret, payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, token.lower())
