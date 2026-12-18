import hashlib
import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
merkle_root = mod.merkle_root
merkle_proof = mod.merkle_proof
verify_proof = mod.verify_proof


def test_single_leaf_uses_0x00_domain_prefix():
    root = merkle_root([b"alpha"])
    assert root == hashlib.sha256(b"\x00alpha").digest()
    assert verify_proof(b"alpha", merkle_proof([b"alpha"], 0), root) is True


def test_four_leaves_inclusion_proofs():
    leaves = [b"a", b"b", b"c", b"d"]
    root = merkle_root(leaves)
    for i, leaf in enumerate(leaves):
        p = merkle_proof(leaves, i)
        assert verify_proof(leaf, p, root) is True


def test_odd_leaf_count_three_leaves():
    leaves = [b"tx1", b"tx2", b"tx3"]
    root = merkle_root(leaves)
    for i, leaf in enumerate(leaves):
        assert verify_proof(leaf, merkle_proof(leaves, i), root) is True


def test_second_preimage_internal_node_as_leaf_rejected():
    # Attacker constructs fake 64-byte leaf equal to left_hash || right_hash of a 2-leaf tree!
    leaves = [b"a", b"b", b"c", b"d"]
    root = merkle_root(leaves)
    h_ab = merkle_root([b"a", b"b"])
    h_cd = merkle_root([b"c", b"d"])
    forged_leaf = h_ab + h_cd
    # Without 0x00/0x01 domain separation, verify_proof(h_ab + h_cd, [], root) returns True!
    assert verify_proof(forged_leaf, [], root) is False


def test_tampered_leaf_rejected():
    leaves = [b"a", b"b", b"c", b"d"]
    root = merkle_root(leaves)
    p = merkle_proof(leaves, 1)
    assert verify_proof(b"B_TAMPERED", p, root) is False


def test_invalid_side_rejected():
    leaves = [b"a", b"b"]
    root = merkle_root(leaves)
    assert verify_proof(b"a", [(b"\x00" * 32, "X")], root) is False


def test_empty_leaves_raises():
    with pytest.raises(ValueError):
        merkle_root([])
    with pytest.raises(ValueError):
        merkle_proof([], 0)


def test_index_out_of_bounds_raises():
    with pytest.raises(IndexError):
        merkle_proof([b"a"], 1)
    with pytest.raises(IndexError):
        merkle_proof([b"a"], -1)
