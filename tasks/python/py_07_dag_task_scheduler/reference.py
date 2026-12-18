from __future__ import annotations

import heapq


def schedule_tasks(tasks: dict[str, list[str]], priorities: dict[str, int] | None = None) -> dict:
    prio = priorities or {}
    deps_map: dict[str, set[str]] = {}
    dependents: dict[str, list[str]] = {t: [] for t in tasks}

    for tid, raw_deps in tasks.items():
        uniq = set(raw_deps)
        for d in uniq:
            if d not in tasks:
                raise ValueError(f"Unknown dependency {d!r} for task {tid!r}")
            if d == tid:
                raise ValueError(f"Self-dependency on task {tid!r}")
            dependents[d].append(tid)
        deps_map[tid] = uniq

    # Serial priority order (Kahn + min-heap on (-priority, tid))
    indeg = {t: len(deps_map[t]) for t in tasks}
    heap: list[tuple[int, str]] = [(-prio.get(t, 0), t) for t, deg in indeg.items() if deg == 0]
    heapq.heapify(heap)
    order: list[str] = []

    while heap:
        _, cur = heapq.heappop(heap)
        order.append(cur)
        for nxt in dependents[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                heapq.heappush(heap, (-prio.get(nxt, 0), nxt))

    if len(order) != len(tasks):
        raise ValueError("Cycle detected in task DAG")

    # Parallel waves
    rem_deg = {t: len(deps_map[t]) for t in tasks}
    ready = sorted([t for t, deg in rem_deg.items() if deg == 0], key=lambda t: (-prio.get(t, 0), t))
    waves: list[list[str]] = []
    while ready:
        waves.append(ready)
        nxt_ready: list[str] = []
        for cur in ready:
            for nxt in dependents[cur]:
                rem_deg[nxt] -= 1
                if rem_deg[nxt] == 0:
                    nxt_ready.append(nxt)
        ready = sorted(nxt_ready, key=lambda t: (-prio.get(t, 0), t))

    return {"order": order, "waves": waves}
