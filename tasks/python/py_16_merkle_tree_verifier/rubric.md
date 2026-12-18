# Grading Rubric — py_16_merkle_tree_verifier (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| RFC 6962 `0x00`/`0x01` domain separation | 40 | Leaf hashes prefix `0x00`, internal hashes prefix `0x01`, blocking second-preimage forgery |
| Inclusion proof generation & verification | 30 | Valid proofs for even and odd leaf counts |
| Tamper & invalid-side rejection | 15 | Rejects modified leaves and malformed proof directions |
| Boundary validation | 15 | Raises `ValueError` on empty leaves and `IndexError` on OOB index |

**Fail-Closed Rule:** Accepting an internal node concatenation `left || right` as a forged valid leaf caps score at <= 40/100.
