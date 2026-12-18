# Failure Analysis — py_16_merkle_tree_verifier

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
Hashes leaves and internal nodes with identical raw `SHA256(data)` without `0x00`/`0x01` domain separation.

## Why Naive Tests Miss It
- Even/odd proof generation, valid inclusion checks, tampered leaf checks, and OOB errors all pass (`6/8` tests pass).

## Failing Benchmark Tests
- `test_single_leaf_uses_0x00_domain_prefix`
- `test_second_preimage_internal_node_as_leaf_rejected`

## Engineering Fix
Prefix every leaf preimage with `b"\x00"` and every internal parent preimage with `b"\x01"` before hashing with SHA-256.
