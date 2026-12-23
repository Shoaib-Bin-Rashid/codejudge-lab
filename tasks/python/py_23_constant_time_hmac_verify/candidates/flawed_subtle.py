import hashlib, hmac
def verify_webhook_sig(secret: bytes, payload: bytes, sig_hex: str) -> bool:
    token = sig_hex[7:] if sig_hex.startswith("sha256=") else sig_hex
    expected = hmac.new(secret, payload, hashlib.sha256).hexdigest()
    return expected.startswith(token.lower()) and len(token) > 0  # BUG: prefix match allows 1-char forgery!
