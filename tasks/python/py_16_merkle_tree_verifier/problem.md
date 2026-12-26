# Task py_16: Domain-Separated Merkle Tree Root & Inclusion Proof Verifier

## Problem Statement
Implement RFC 6962 style domain-separated SHA-256 Merkle hashing:
- Leaf hash: `SHA256(b"\x00" + leaf_bytes)`
- Internal node hash: `SHA256(b"\x01" + left_hash + right_hash)`
- Odd node promotion: when a level has an odd number of nodes, **duplicate the last node** (`pair = (nodes[-1], nodes[-1])`) to form the parent level.
- The tree is built bottom-up, pairing adjacent nodes left to right, until one node (the root) remains. A single leaf's root is its leaf hash.
- Empty leaf list raises `ValueError` (in `merkle_root` and in `merkle_proof`, where it takes precedence over the index check).
- All hashes are raw 32-byte digests (`bytes`), not hex strings.

Implement:
1. `merkle_root(leaves: list[bytes]) -> bytes`
2. `merkle_proof(leaves: list[bytes], index: int) -> list[tuple[bytes, str]]` where each tuple is `(sibling_hash, side)` with `side` in `{"L", "R"}` indicating whether `sibling_hash` is on the left or right of the current hash. Raise `IndexError` if `index` out of range (`index < 0` or `index >= len(leaves)`; negative indices are NOT accepted). The proof lists one entry per level from the leaf level up to just below the root; a single-leaf tree has the empty proof `[]`. For a duplicated last node the sibling is its own hash with side `"R"`.
3. `verify_proof(leaf: bytes, proof: list[tuple[bytes, str]], expected_root: bytes) -> bool`: verifies inclusion strictly using domain-separated leaf & internal prefixes (immune to second-preimage attacks where an attacker submits an internal 64-byte `left||right` concatenation as a fake leaf!).
   Start with the leaf hash of `leaf`; for each `(sibling_hash, side)` in order compute `node(sibling_hash, current)` when `side == "L"` and `node(current, sibling_hash)` when `side == "R"`; return whether the final value equals `expected_root`. Any other `side` value makes the result `False` (no exception). Returns a real `bool`.

## Example
With `H0(x) = SHA256(b"\x00" + x)` and `H1(l, r) = SHA256(b"\x01" + l + r)`:
```python
leaves = [b"a", b"b", b"c"]
merkle_root(leaves)       # H1(H1(H0(b"a"), H0(b"b")), H1(H0(b"c"), H0(b"c")))
                          # hex: e9636069c740c9ff51625b01a0b040396d265a9b920cc6febdfa5ecc9f58ecce
merkle_proof(leaves, 2)   # [(H0(b"c"), "R"), (H1(H0(b"a"), H0(b"b")), "L")]
verify_proof(b"c", merkle_proof(leaves, 2), merkle_root(leaves))   # True
merkle_proof([b"x"], 0)   # []
```
