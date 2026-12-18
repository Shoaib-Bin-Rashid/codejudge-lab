# Task py_16: Domain-Separated Merkle Tree Root & Inclusion Proof Verifier

## Problem Statement
Implement RFC 6962 style domain-separated SHA-256 Merkle hashing:
- Leaf hash: `SHA256(b"\x00" + leaf_bytes)`
- Internal node hash: `SHA256(b"\x01" + left_hash + right_hash)`
- Odd node promotion: when a level has an odd number of nodes, duplicate the last node (`hash(last, last)`) OR Wait — exact contract:
  **duplicate the last node** (`pair = (nodes[-1], nodes[-1])`) to form the parent level.
- Empty leaf list raises `ValueError`.

Implement:
1. `merkle_root(leaves: list[bytes]) -> bytes`
2. `merkle_proof(leaves: list[bytes], index: int) -> list[tuple[bytes, str]]` where each tuple is `(sibling_hash, side)` with `side` in `{"L", "R"}` indicating whether `sibling_hash` is on the left or right of the current hash. Raise `IndexError` if `index` out of range.
3. `verify_proof(leaf: bytes, proof: list[tuple[bytes, str]], expected_root: bytes) -> bool`: verifies inclusion strictly using domain-separated leaf & internal prefixes (immune to second-preimage attacks where an attacker submits an internal 64-byte `left||right` concatenation as a fake leaf!).
