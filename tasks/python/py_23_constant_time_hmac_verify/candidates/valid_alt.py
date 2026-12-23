import hashlib, hmac
def verify_webhook_sig(secret: bytes, payload: bytes, sig_hex: str) -> bool:
    if not isinstance(secret, bytes) or not isinstance(payload, bytes) or not isinstance(sig_hex, str):
        return False
    raw = sig_hex.removeprefix("sha256=").strip().lower()
    if len(raw) != 64:
        return False
    try:
        cand = bytes.fromhex(raw)
    except ValueError:
        return False
    digest = hmac.new(secret, payload, hashlib.sha256).digest()
    return hmac.compare_digest(digest, cand)
