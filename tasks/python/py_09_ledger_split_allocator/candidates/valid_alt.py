from __future__ import annotations

from fractions import Fraction


def allocate_minor_units(total_minor: int, weights: dict[str, int]) -> dict[str, int]:
    if not weights or any(v < 0 for v in weights.values()):
        raise ValueError("Invalid weights")
    w_sum = sum(weights.values())
    if w_sum == 0:
        raise ValueError("Zero total weight")

    neg = total_minor < 0
    mag = -total_minor if neg else total_minor

    floors: dict[str, int] = {}
    fracs: dict[str, Fraction] = {}
    for k, w in weights.items():
        if w == 0:
            floors[k] = 0
            continue
        exact = Fraction(mag * w, w_sum)
        fl = int(exact)
        floors[k] = fl
        fracs[k] = exact - fl

    rem_units = mag - sum(floors.values())
    ranked = sorted(fracs.keys(), key=lambda k: (-fracs[k], -weights[k], k))
    for k in ranked[:rem_units]:
        floors[k] += 1

    return {k: (-floors[k] if neg else floors[k]) for k in weights}
