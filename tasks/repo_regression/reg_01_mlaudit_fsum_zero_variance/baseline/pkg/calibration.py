from __future__ import annotations
import math
from pkg.metrics import validate_probabilities

def _naive_sum(vals: list[float]) -> float:
    total = 0.0
    for v in vals:
        total += v
    return total

def summarize_probabilities(probs: list[float]) -> dict[str, float | bool]:
    validate_probabilities(probs)
    n = len(probs)
    mean = _naive_sum(probs) / n
    var = _naive_sum([(p - mean) ** 2 for p in probs]) / n
    std = math.sqrt(var)
    return {'mean': mean, 'std': std, 'collapsed': std == 0.0}
