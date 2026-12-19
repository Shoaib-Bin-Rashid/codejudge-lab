1. Constant probability vectors (e.g. `[0.05] * 50`, `[0.1] * 100`) MUST return `std == 0.0` and `collapsed is True`.
2. Vectors with genuine tiny variance (`[0.5, 0.5 + 1e-7]`) MUST return `std > 0.0` and `collapsed is False`.
3. `brier_score()` and `validate_probabilities()` in `pkg/metrics.py` MUST remain unchanged and green.
