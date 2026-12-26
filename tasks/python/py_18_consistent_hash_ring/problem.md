# Task py_18: Consistent Hash Ring with Virtual Nodes

## Problem Statement
Implement `class ConsistentHashRing(replicas: int = 100)`:
- `replicas <= 0` raises `ValueError`.
- `add_node(node_id: str) -> None`: adds `replicas` deterministic virtual nodes hashed via SHA-256 (`f"{node_id}#{i}"`) onto a sorted ring. Adding an already-present `node_id` is an idempotent no-op (must NOT duplicate virtual nodes!).
- `remove_node(node_id: str) -> None`: removes all virtual nodes for `node_id` cleanly (no-op if absent).
- `get_node(key: str) -> str`: maps `key` via SHA-256 to the first ring entry clockwise (`>= hash(key)`), wrapping around to index `0` if larger than max ring hash. Raises `LookupError` if ring is empty.
- `get_nodes(key: str, count: int) -> list[str]`: returns up to `count` **distinct physical nodes** in clockwise preference order (skipping duplicate virtual nodes belonging to an already-selected physical node!). The walk starts at the same ring entry `get_node(key)` uses, so the first element equals `get_node(key)`. If fewer than `count` physical nodes exist, all of them are returned. `count` is a positive integer. Raises `LookupError` if the ring is empty.

Routing must be deterministic, and removing a node must not move any key that was mapped to a different node.
`replicas` may be passed positionally or by keyword.

## Example
```python
r = ConsistentHashRing(replicas=20)
r.add_node("a")
r.add_node("a")          # no-op
r.get_node("x")          # "a"
r.get_nodes("x", 3)      # ["a"]  (only one physical node)
r.remove_node("ghost")   # no-op
r.remove_node("a")
r.get_node("x")          # raises LookupError
```
