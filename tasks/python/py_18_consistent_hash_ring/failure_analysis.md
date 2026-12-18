# Failure Analysis — py_18_consistent_hash_ring

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
`get_nodes()` slices consecutive ring slots without skipping duplicate virtual nodes of the same physical server, causing replication factor 3 to store multiple copies on the exact same host (silent fault-tolerance failure).

## Why Naive Tests Miss It
- Single-key routing, minimal key movement, and empty-ring errors all pass (`5/8` tests pass).

## Failing Benchmark Tests
- `test_get_nodes_returns_distinct_physical_nodes`
- `test_get_nodes_caps_at_physical_node_count`
- `test_idempotent_add_node`

## Engineering Fix
Walk clockwise around the ring tracking a `seen` set of physical node IDs until `min(count, len(physical_nodes))` distinct hosts are collected.
