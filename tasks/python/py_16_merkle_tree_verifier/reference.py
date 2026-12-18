from __future__ import annotations

import hashlib


def _hash_leaf(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def _hash_node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def merkle_root(leaves: list[bytes]) -> bytes:
    if not leaves:
        raise ValueError("leaves must not be empty")
    level = [_hash_leaf(x) for x in leaves]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        level = [_hash_node(level[i], level[i + 1]) for i in range(0, len(level), 2)]
    return level[0]


def merkle_proof(leaves: list[bytes], index: int) -> list[tuple[bytes, str]]:
    if not leaves:
        raise ValueError("leaves must not be empty")
    if index < 0 or index >= len(leaves):
        raise IndexError("leaf index out of range")
    level = [_hash_leaf(x) for x in leaves]
    idx = index
    proof: list[tuple[bytes, str]] = []
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        if idx % 2 == 0:
            proof.append((level[idx + 1], "R"))
        else:
            proof.append((level[idx - 1], "L"))
        level = [_hash_node(level[i], level[i + 1]) for i in range(0, len(level), 2)]
        idx //= 2
    return proof


def verify_proof(leaf: bytes, proof: list[tuple[bytes, str]], expected_root: bytes) -> bool:
    cur = _hash_leaf(leaf)
    for sibling, side in proof:
        if side == "L":
            cur = _hash_node(sibling, cur)
        elif side == "R":
            cur = _hash_node(cur, sibling)
        else:
            return False
    return cur == expected_root
