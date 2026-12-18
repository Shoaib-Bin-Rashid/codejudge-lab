"""Valid alternative implementation using explicit charset validation and burned-code set."""

from __future__ import annotations

import base64
import hashlib
import hmac
import string

_UNRESERVED = frozenset(string.ascii_letters + string.digits + "-._~")
_B64URL = frozenset(string.ascii_letters + string.digits + "-_")


def compute_s256_challenge(code_verifier: str) -> str:
    if not isinstance(code_verifier, str):
        raise ValueError("code_verifier must be str")
    if not (43 <= len(code_verifier) <= 128) or any(ch not in _UNRESERVED for ch in code_verifier):
        raise ValueError("Invalid RFC 7636 code_verifier")
    raw = hashlib.sha256(code_verifier.encode("ascii")).digest()
    encoded = base64.urlsafe_b64encode(raw).decode("ascii")
    return encoded.replace("=", "")


class PKCEStore:
    def __init__(self) -> None:
        self._active: dict[str, tuple[str, int]] = {}
        self._consumed: set[str] = set()

    def register(self, auth_code: str, code_challenge: str, method: str, expires_at: int) -> None:
        if not auth_code or auth_code in self._active or auth_code in self._consumed:
            raise ValueError("Invalid or duplicate auth_code")
        if method != "S256":
            raise ValueError("PKCE downgrade rejected: method must be S256")
        if len(code_challenge) != 43 or any(ch not in _B64URL for ch in code_challenge):
            raise ValueError("Malformed S256 code_challenge")
        self._active[auth_code] = (code_challenge, int(expires_at))

    def redeem(self, auth_code: str, code_verifier: str, now: int) -> bool:
        if auth_code in self._consumed or auth_code not in self._active:
            return False
        challenge, expires_at = self._active[auth_code]
        if now > expires_at:
            return False
        try:
            candidate = compute_s256_challenge(code_verifier)
        except ValueError:
            return False
        if hmac.compare_digest(candidate.encode("ascii"), challenge.encode("ascii")):
            del self._active[auth_code]
            self._consumed.add(auth_code)
            return True
        return False
