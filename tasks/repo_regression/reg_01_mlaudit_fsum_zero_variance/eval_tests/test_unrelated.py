import pytest
from pkg.metrics import brier_score, validate_probabilities

def test_brier_perfect_and_inverse():
    assert brier_score([1, 0], [1.0, 0.0]) == 0.0
    assert brier_score([1, 0], [0.0, 1.0]) == 1.0

def test_validate_bounds():
    with pytest.raises(ValueError):
        validate_probabilities([-0.1])
