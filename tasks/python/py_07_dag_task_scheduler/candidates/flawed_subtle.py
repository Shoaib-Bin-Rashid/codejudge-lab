from __future__ import annotations

from collections import deque


def schedule_tasks(tasks: dict[str, list[str]], priorities: dict[str, int] | None = None) -> dict:
    # Subtle bugs:
    # 1. Does NOT deduplicate raw_deps -> duplicate dep ["A", "A"] increments indegree twice while A decrements once -> false cycle!
    # 2. Uses FIFO deque instead of priority queue for serial order -> ignores newly unblocked higher-priority tasks!
    prio = priorities or {}
    indeg = {t: 0 for t in tasks}
    adj = {t: [] for t in tasks}
    for t, deps in tasks.items():
        for d in deps:
            if d not in tasks:
                raise ValueError("missing dep")
            adj[d].append(t)
            indeg[t] += 1

    ready = sorted([t for t, d in indeg.items() if d == 0], key=lambda x: (-prio.get(x, 0), x))
    q = deque(ready)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        newly = []
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                newly.append(v)
        for v in sorted(newly, key=lambda x: (-prio.get(x, 0), x)):
            q.append(v)

    if len(order) != len(tasks):
        raise ValueError("cycle")

    return {"order": order, "waves": [order] if order else []}
