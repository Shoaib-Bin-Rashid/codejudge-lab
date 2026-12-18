import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
CircuitBreaker = mod.CircuitBreaker


def test_opens_after_threshold_failures():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=10.0)
    assert cb.allow_request(0.0) is True
    cb.record_failure(0.0)
    assert cb.state(1.0) == "CLOSED"
    cb.record_failure(1.0)
    assert cb.state(2.0) == "OPEN"
    assert cb.allow_request(5.0) is False


def test_half_open_allows_only_single_concurrent_probe():
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=10.0)
    cb.record_failure(0.0)
    assert cb.state(10.0) == "HALF_OPEN"
    assert cb.allow_request(10.0) is True   # First probe admitted
    assert cb.allow_request(10.1) is False  # Second concurrent probe MUST be blocked!
    assert cb.allow_request(10.2) is False


def test_half_open_success_closes_and_resets_counter():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=5.0)
    cb.record_failure(0.0)
    cb.record_failure(1.0)
    assert cb.allow_request(6.0) is True
    cb.record_success(6.5)
    assert cb.state(7.0) == "CLOSED"
    # One new failure must NOT immediately re-open because counter was reset!
    cb.record_failure(7.0)
    assert cb.state(7.1) == "CLOSED"


def test_half_open_failure_reopens_with_fresh_timeout():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=10.0)
    cb.record_failure(0.0)
    cb.record_failure(1.0)
    assert cb.allow_request(11.0) is True
    cb.record_failure(12.0)
    assert cb.state(15.0) == "OPEN"
    assert cb.allow_request(21.9) is False
    assert cb.allow_request(22.0) is True


def test_success_in_closed_resets_consecutive_failures():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=5.0)
    cb.record_failure(0.0)
    cb.record_success(1.0)
    cb.record_failure(2.0)
    assert cb.state(2.5) == "CLOSED"


def test_exact_recovery_boundary():
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=10.0)
    cb.record_failure(5.0)
    assert cb.state(14.999) == "OPEN"
    assert cb.state(15.0) == "HALF_OPEN"


def test_re_admits_requests_after_recovery():
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=5.0)
    cb.record_failure(0.0)
    assert cb.allow_request(5.0) is True
    cb.record_success(5.1)
    assert cb.allow_request(5.2) is True
    assert cb.allow_request(5.3) is True


def test_invalid_config_raises():
    with pytest.raises(ValueError):
        CircuitBreaker(0, 5.0)
    with pytest.raises(ValueError):
        CircuitBreaker(2, 0.0)
