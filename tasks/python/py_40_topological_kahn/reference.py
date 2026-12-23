import heapq
def topo_sort(nodes: list[str], edges: list[tuple[str, str]]) -> list[str]:
    adj = {n: [] for n in nodes}
    indeg = {n: 0 for n in nodes}
    for u, v in edges:
        if u not in adj or v not in adj: raise ValueError('unknown node')
        adj[u].append(v); indeg[v] += 1
    heap = [n for n, d in indeg.items() if d == 0]
    heapq.heapify(heap)
    out = []
    while heap:
        u = heapq.heappop(heap); out.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: heapq.heappush(heap, v)
    if len(out) != len(nodes): raise ValueError('cycle detected')
    return out
