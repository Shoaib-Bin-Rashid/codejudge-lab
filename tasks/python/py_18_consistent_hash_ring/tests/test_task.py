import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
ConsistentHashRing = mod.ConsistentHashRing


def test_deterministic_routing_and_wraparound():
    r = ConsistentHashRing(replicas=50)
    for n in ("n1", "n2", "n3"):
        r.add_node(n)
    first = r.get_node("user:42")
    assert first in {"n1", "n2", "n3"}
    assert r.get_node("user:42") == first


def test_get_nodes_returns_distinct_physical_nodes():
    r = ConsistentHashRing(replicas=100)
    for n in ("n1", "n2", "n3"):
        r.add_node(n)
    for i in range(50):
        replicas = r.get_nodes(f"key-{i}", 3)
        assert len(replicas) == 3
        assert len(set(replicas)) == 3


def test_get_nodes_caps_at_physical_node_count():
    r = ConsistentHashRing(replicas=50)
    r.add_node("only-node")
    assert r.get_nodes("k", 5) == ["only-node"]


def test_minimal_key_movement_on_node_removal():
    r = ConsistentHashRing(replicas=100)
    for n in ("n1", "n2", "n3", "n4"):
        r.add_node(n)
    before = {f"k{i}": r.get_node(f"k{i}") for i in range(400)}
    r.remove_node("n4")
    after = {f"k{i}": r.get_node(f"k{i}") for i in range(400)}
    # Keys not on n4 MUST stay on the exact same node!
    for k, old_node in before.items():
        if old_node != "n4":
            assert after[k] == old_node
        else:
            assert after[k] in {"n1", "n2", "n3"}


def test_idempotent_add_node():
    r = ConsistentHashRing(replicas=20)
    r.add_node("a")
    r.add_node("a")
    assert r.get_nodes("x", 3) == ["a"]


def test_remove_absent_node_noop():
    r = ConsistentHashRing(replicas=10)
    r.add_node("a")
    r.remove_node("ghost")
    assert r.get_node("k") == "a"


def test_empty_ring_raises_lookup_error():
    r = ConsistentHashRing(replicas=10)
    with pytest.raises(LookupError):
        r.get_node("k")
    with pytest.raises(LookupError):
        r.get_nodes("k", 2)


def test_invalid_replicas_raises():
    with pytest.raises(ValueError):
        ConsistentHashRing(0)
