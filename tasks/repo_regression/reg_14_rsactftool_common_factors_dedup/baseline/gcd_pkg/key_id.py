import hashlib

def modulus_fingerprint(n: int) -> str:
    return hashlib.sha256(str(n).encode()).hexdigest()[:12]
