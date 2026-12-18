# Grading Rubric — py_18_consistent_hash_ring (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Distinct physical-node replication (`get_nodes`) | 40 | Skips duplicate virtual nodes of already-selected physical hosts and caps at `len(physical_nodes)` |
| Minimal key remapping on topology change | 30 | Removing node X only moves keys previously owned by X |
| Idempotent add & safe remove | 15 | Duplicate `add_node` is a no-op; absent `remove_node` is safe |
| Empty ring & parameter errors | 15 | Raises `LookupError` on empty ring and `ValueError` on `replicas <= 0` |
