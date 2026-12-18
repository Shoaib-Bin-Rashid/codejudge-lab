from __future__ import annotations


def schedule_tasks(tasks: dict[str, list[str]], priorities: dict[str, int] | None = None) -> dict:
    p = priorities or {}
    clean_deps: dict[str, set[str]] = {}
    for node, raw in tasks.items():
        s = set(raw)
        for dep in s:
            if dep not in tasks:
                raise ValueError(f"Missing dep {dep}")
            if dep == node:
                raise ValueError("Self cycle")
        clean_deps[node] = s

    # DFS cycle detection + wave depth calculation
    state: dict[str, int] = {}  # 0=unvisited, 1=visiting, 2=done
    depth: dict[str, int] = {}

    def dfs(u: str) -> int:
        st = state.get(u, 0)
        if st == 1:
            raise ValueError("Cycle detected")
        if st == 2:
            return depth[u]
        state[u] = 1
        d = 0
        for dep in clean_deps[u]:
            d = max(d, dfs(dep) + 1)
        state[u] = 2
        depth[u] = d
        return d

    for node in tasks:
        dfs(node)

    # Serial priority order
    done: set[str] = set()
    order: list[str] = []
    while len(done) < len(tasks):
        available = [n for n in tasks if n not in done and clean_deps[n].issubset(done)]
        available.sort(key=lambda n: (-p.get(n, 0), n))
        chosen = available[0]
        done.add(chosen)
        order.append(chosen)

    max_d = max(depth.values(), default=-1)
    waves: list[list[str]] = []
    for lv in range(max_d + 1):
        w = [n for n, d in depth.items() if d == lv]
        w.sort(key=lambda n: (-p.get(n, 0), n))
        waves.append(w)

    return {"order": order, "waves": waves}
