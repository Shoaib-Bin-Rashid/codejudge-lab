# Failure Analysis — py_40_topological_kahn

## Defect in `candidates/flawed_subtle.py`
Ready nodes are taken from a FIFO list in input order rather than in lexicographic order, and the result is returned without checking that every node was emitted, so nodes on a cycle are silently dropped.

## Exposing Input
- `topo_sort(['a', 'b'], [('a', 'b'), ('b', 'a')])`: reference raises `ValueError`, flawed solution `[]`.
- `topo_sort(['z', 'a'], [])`: reference `['a', 'z']`, flawed solution `['z', 'a']`.

## Failing Benchmark Tests
- `test_cycle_raises`
- `test_lex_order`
