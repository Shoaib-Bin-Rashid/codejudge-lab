from __future__ import annotations

def validate_probabilities(probs: list[float]) -> None:
    if not probs:
        raise ValueError('empty probs')
    for p in probs:
        if p < 0.0 or p > 1.0:
            raise ValueError('out of bounds')

def brier_score(y_true: list[int], probs: list[float]) -> float:
    validate_probabilities(probs)
    return sum((y - p) ** 2 for y, p in zip(y_true, probs)) / len(probs)
