from __future__ import annotations


def allocate_minor_units(total_minor: int, weights: dict[str, int]) -> dict[str, int]:
    if not weights or any(w < 0 for w in weights.values()) or sum(weights.values()) <= 0:
        raise ValueError("invalid weights")
    w_sum = sum(weights.values())
    out = {}
    for pid, w in weights.items():
        out[pid] = int(round(total_minor * (w / w_sum)))
    return out
