from __future__ import annotations


def allocate_minor_units(total_minor: int, weights: dict[str, int]) -> dict[str, int]:
    # Subtle financial bugs:
    # 1. Uses float multiplication & round(), violating exact conservation on 100/3 (returns 33,33,33 = 99)
    # 2. Gives leftover blindly to the first key instead of largest remainder + tie-break
    # 3. Fails on negative totals when using // without sign handling
    if not weights or any(w < 0 for w in weights.values()) or sum(weights.values()) <= 0:
        raise ValueError("invalid weights")
    w_sum = sum(weights.values())
    out = {}
    for pid, w in weights.items():
        out[pid] = int(round(total_minor * (w / w_sum)))
    return out
