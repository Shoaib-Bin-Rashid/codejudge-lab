# Deterministic Topological Sort with Cycle Detection

## Task
Return a deterministic topological order of a directed graph. An edge `(u, v)` means `u` must come before `v`.

Use only the Python standard library and define exactly this interface:

```python
def topo_sort(nodes: list[str], edges: list[tuple[str, str]]) -> list[str]
```

## Requirements
- The result contains every node of `nodes` exactly once, and every edge's source comes before its target.
- The order is fully determined: repeatedly output the lexicographically smallest node among those whose predecessors have all been output already (Kahn's algorithm with the ready set kept sorted). With no edges the result is simply the sorted node list.
- If the graph contains a cycle, raise `ValueError`.
- If an edge names a node that is not in `nodes`, raise `ValueError`.

## Examples
```python
topo_sort(['a', 'b', 'c'], [('a', 'c'), ('b', 'c')])  # -> ['a', 'b', 'c']
topo_sort(['z', 'a'], [])  # -> ['a', 'z']
topo_sort(['c', 'b', 'a'], [('c', 'a')])  # -> ['b', 'c', 'a']
topo_sort(['a', 'b'], [('a', 'b'), ('b', 'a')])  # raises ValueError
```
