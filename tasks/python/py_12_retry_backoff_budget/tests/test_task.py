import math
import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
compute_retry_delay = mod.compute_retry_delay


def test_exponential_backoff_and_cap():
    assert math.isclose(compute_retry_delay(0, 1.0, 10.0, 100.0), 1.0)
    assert math.isclose(compute_retry_delay(2, 1.0, 10.0, 100.0), 4.0)
    assert math.isclose(compute_retry_delay(5, 1.0, 10.0, 100.0), 10.0)


def test_jitter_scales_computed_backoff():
    assert math.isclose(compute_retry_delay(2, 1.0, 10.0, 100.0, jitter_factor=0.5), 2.0)


def test_retry_after_not_shortened_by_jitter():
    assert math.isclose(compute_retry_delay(0, 1.0, 10.0, 60.0, retry_after=15.0, jitter_factor=0.25), 15.0)


def test_delay_exceeding_budget_returns_none():
    assert compute_retry_delay(3, 1.0, 30.0, remaining_budget=5.0) is None
    assert compute_retry_delay(0, 1.0, 30.0, remaining_budget=5.0, retry_after=10.0) is None


def test_huge_attempt_no_overflow_error():
    assert math.isclose(compute_retry_delay(5000, 1.0, 30.0, remaining_budget=60.0), 30.0)


def test_exact_budget_boundary_allowed():
    assert math.isclose(compute_retry_delay(2, 1.0, 10.0, remaining_budget=4.0), 4.0)


def test_zero_or_negative_budget_returns_none():
    assert compute_retry_delay(0, 1.0, 10.0, remaining_budget=0.0) is None
    assert compute_retry_delay(0, 1.0, 10.0, remaining_budget=-1.0) is None


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        compute_retry_delay(-1, 1.0, 10.0, 10.0)
    with pytest.raises(ValueError):
        compute_retry_delay(0, 10.0, 5.0, 10.0)
    with pytest.raises(ValueError):
        compute_retry_delay(0, 1.0, 10.0, 10.0, retry_after=-2.0)
