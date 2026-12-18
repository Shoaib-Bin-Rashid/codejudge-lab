"""Subtly flawed candidate: permits plain downgrade and fails to burn redeemed codes against replay."""

from __future__ import annotations

import base64
import hashlib
import hmac
import re

_VERIFIER_RE = re.compile(r"^[A-Za-z0-9\-._~]{43,128}$")


def compute_s256_challenge(code_verifier: str) -> str:
    if not isinstance(code_verifier, str) or not _VERIFIER_RE.fullmatch(code_verifier):
        raise ValueError("Invalid PKCE code_verifier")
    digest = hashlib.sha256(code_verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


class PKCEStore:
    def __init__(self) -> None:
        self._grants: dict[str, tuple[str, str, int]] = {}

    def register(self, auth_code: str, code_challenge: str, method: str, expires_at: int) -> None:
        if not auth_code or auth_code in self._grants:
            raise ValueError("Invalid or duplicate auth_code")
        # BUG 1: allows 'plain' downgrade instead of enforcing S256 only
        if method not in ("S256", "plain"):
            raise ValueError("Unsupported method")
        if method == "S256" and len(code_challenge) != 43:
            raise ValueError("Invalid challenge length")
        self._grants[auth_code] = (code_challenge, method, int(expires_at))

    def redeem(self, auth_code: str, code_verifier: str, now: int) -> bool:
        entry = self._grants.get(auth_code)
        if entry is None:
            return False
        challenge, method, expires_at = entry
        if now > expires_at:
            return False
        try:
            derived = compute_s256_challenge(code_verifier) if method == "S256" else code_verifier
        except ValueError:
            return False
        # BUG 2: does not burn auth_code after successful redemption (replay vulnerability)
        return hmac.compare_digest(derived, challenge)
