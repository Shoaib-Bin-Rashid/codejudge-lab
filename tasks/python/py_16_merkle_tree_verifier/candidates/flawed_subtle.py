from __future__ import annotations

import hashlib


def _h(data: bytes) -> bytes:
    # Classic Merkle second-preimage CVE: NO 0x00 / 0x01 domain separation between leaves and internal nodes!
    return hashlib.sha256(data).digest()


def merkle_root(leaves: list[bytes]) -> bytes:
    if not leaves:
        raise ValueError("empty")
    level = [_h(x) for x in leaves]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        level = [_h(level[i] + level[i + 1]) for i in range(0, len(level), 2)]
    return level[0]


def merkle_proof(leaves: list[bytes], index: int) -> list[tuple[bytes, str]]:
    if not leaves:
        raise ValueError("empty")
    if index < 0 or index >= len(leaves):
        raise IndexError("oob")
    level = [_h(x) for x in leaves]
    idx = index
    proof = []
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        if idx % 2 == 0:
            proof.append((level[idx + 1], "R"))
        else:
            proof.append((level[idx - 1], "L"))
        level = [_h(level[i] + level[i + 1]) for i in range(0, len(level), 2)]
        idx //= 2
    return proof


def verify_proof(leaf: bytes, proof: list[tuple[bytes, str]], expected_root: bytes) -> bool:
    cur = _h(leaf)
    for sib, side in proof:
        if side == "L":
            cur = _h(sib + cur)
        elif side == "R":
            cur = _h(cur + sib)
        else:
            return False
    return cur == expected_root
