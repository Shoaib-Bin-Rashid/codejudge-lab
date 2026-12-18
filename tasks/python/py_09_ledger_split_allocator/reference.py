from __future__ import annotations


def allocate_minor_units(total_minor: int, weights: dict[str, int]) -> dict[str, int]:
    if not weights:
        raise ValueError("weights cannot be empty")
    if any(w < 0 for w in weights.values()):
        raise ValueError("weights must be non-negative")
    total_weight = sum(weights.values())
    if total_weight <= 0:
        raise ValueError("sum of weights must be > 0")

    sign = -1 if total_minor < 0 else 1
    abs_total = abs(total_minor)

    bases: dict[str, int] = {}
    remainders: list[tuple[int, int, str]] = []
    allocated = 0

    for pid, w in weights.items():
        if w == 0:
            bases[pid] = 0
            continue
        num = abs_total * w
        q, r = divmod(num, total_weight)
        bases[pid] = q
        allocated += q
        remainders.append((-r, -w, pid))

    leftover = abs_total - allocated
    remainders.sort()
    for i in range(leftover):
        _, _, pid = remainders[i]
        bases[pid] += 1

    return {pid: sign * bases[pid] for pid in weights}
