from __future__ import annotations

import hashlib
import hmac


def _leaf_digest(raw: bytes) -> bytes:
    h = hashlib.sha256()
    h.update(b"\x00")
    h.update(raw)
    return h.digest()


def _parent_digest(a: bytes, b: bytes) -> bytes:
    h = hashlib.sha256()
    h.update(b"\x01")
    h.update(a)
    h.update(b)
    return h.digest()


def _build_layers(leaves: list[bytes]) -> list[list[bytes]]:
    if not leaves:
        raise ValueError("empty leaves")
    layers = [[_leaf_digest(item) for item in leaves]]
    while len(layers[-1]) > 1:
        cur = list(layers[-1])
        if len(cur) & 1:
            cur.append(cur[-1])
        nxt = [_parent_digest(cur[i], cur[i + 1]) for i in range(0, len(cur), 2)]
        layers.append(nxt)
    return layers


def merkle_root(leaves: list[bytes]) -> bytes:
    return _build_layers(leaves)[-1][0]


def merkle_proof(leaves: list[bytes], index: int) -> list[tuple[bytes, str]]:
    if not leaves:
        raise ValueError("empty leaves")
    if not (0 <= index < len(leaves)):
        raise IndexError("oob")
    layers = _build_layers(leaves)
    idx = index
    steps: list[tuple[bytes, str]] = []
    for layer in layers[:-1]:
        padded = list(layer) + ([layer[-1]] if len(layer) & 1 else [])
        sib_idx = idx ^ 1
        side = "R" if (idx % 2 == 0) else "L"
        steps.append((padded[sib_idx], side))
        idx >>= 1
    return steps


def verify_proof(leaf: bytes, proof: list[tuple[bytes, str]], expected_root: bytes) -> bool:
    acc = _leaf_digest(leaf)
    for sib, side in proof:
        if side not in ("L", "R"):
            return False
        acc = _parent_digest(sib, acc) if side == "L" else _parent_digest(acc, sib)
    return hmac.compare_digest(acc, expected_root)
