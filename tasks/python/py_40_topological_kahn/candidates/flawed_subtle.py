def topo_sort(nodes: list[str], edges: list[tuple[str, str]]) -> list[str]:
    adj = {n: [] for n in nodes}; indeg = {n: 0 for n in nodes}
    for u, v in edges: adj[u].append(v); indeg[v] += 1
    q = [n for n in nodes if indeg[n] == 0]
    out = []
    while q:
        u = q.pop(0); out.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return out  # BUG: silently drops cyclic nodes & non-lexicographic!
