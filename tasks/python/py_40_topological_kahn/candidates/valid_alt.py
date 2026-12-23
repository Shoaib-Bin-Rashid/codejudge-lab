def topo_sort(nodes: list[str], edges: list[tuple[str, str]]) -> list[str]:
    adj = {n: [] for n in nodes}; indeg = {n: 0 for n in nodes}
    for u, v in edges:
        if u not in adj or v not in adj: raise ValueError('bad edge')
        adj[u].append(v); indeg[v] += 1
    ready = sorted(n for n, d in indeg.items() if d == 0)
    res = []
    while ready:
        u = ready.pop(0); res.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: ready.append(v); ready.sort()
    if len(res) != len(nodes): raise ValueError('cycle')
    return res
