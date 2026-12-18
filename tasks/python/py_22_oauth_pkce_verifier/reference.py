"""Reference implementation for py_22_oauth_pkce_verifier."""

from __future__ import annotations

import base64
import hashlib
import hmac
import re
from dataclasses import dataclass

_VERIFIER_RE = re.compile(r"^[A-Za-z0-9\-._~]{43,128}$")
_CHALLENGE_RE = re.compile(r"^[A-Za-z0-9\-_]{43}$")


def compute_s256_challenge(code_verifier: str) -> str:
    if not isinstance(code_verifier, str) or not _VERIFIER_RE.fullmatch(code_verifier):
        raise ValueError("Invalid PKCE code_verifier format or length")
    digest = hashlib.sha256(code_verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


@dataclass
class _Grant:
    challenge: str
    expires_at: int
    used: bool = False


class PKCEStore:
    def __init__(self) -> None:
        self._grants: dict[str, _Grant] = {}

    def register(self, auth_code: str, code_challenge: str, method: str, expires_at: int) -> None:
        if not auth_code:
            raise ValueError("auth_code must be non-empty")
        if method != "S256":
            raise ValueError("Only S256 PKCE method is permitted")
        if not isinstance(code_challenge, str) or not _CHALLENGE_RE.fullmatch(code_challenge):
            raise ValueError("Invalid unpadded base64url S256 code_challenge")
        if auth_code in self._grants:
            raise ValueError("Duplicate auth_code")
        self._grants[auth_code] = _Grant(challenge=code_challenge, expires_at=int(expires_at))

    def redeem(self, auth_code: str, code_verifier: str, now: int) -> bool:
        grant = self._grants.get(auth_code)
        if grant is None or grant.used or now > grant.expires_at:
            return False
        try:
            derived = compute_s256_challenge(code_verifier)
        except ValueError:
            return False
        if not hmac.compare_digest(derived, grant.challenge):
            return False
        grant.used = True
        return True
