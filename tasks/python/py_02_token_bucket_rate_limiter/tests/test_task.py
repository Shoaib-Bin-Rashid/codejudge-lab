import math
import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
TokenBucket = mod.TokenBucket


def test_basic_burst_and_rejection():
    tb = TokenBucket(capacity=5, refill_rate=1.0, start_time=10.0)
    assert tb.allow(3, now=10.0) is True
    assert tb.allow(3, now=10.0) is False
    assert math.isclose(tb.tokens_available(10.0), 2.0)


def test_refill_capped_at_capacity():
    tb = TokenBucket(capacity=10, refill_rate=5.0, initial_tokens=2, start_time=0.0)
    assert math.isclose(tb.tokens_available(100.0), 10.0)
    assert tb.allow(10, now=100.0) is True
    assert math.isclose(tb.tokens_available(100.0), 0.0)


def test_backward_clock_skew_does_not_drain_tokens():
    tb = TokenBucket(capacity=10, refill_rate=2.0, initial_tokens=5, start_time=100.0)
    assert tb.allow(2, now=95.0) is True
    assert math.isclose(tb.tokens_available(90.0), 3.0)
    # Forward movement from 100.0 (not 95.0) refills only 2s -> +4 tokens = 7
    assert math.isclose(tb.tokens_available(102.0), 7.0)


def test_retry_after_impossible_cost_returns_inf():
    tb = TokenBucket(capacity=5, refill_rate=2.0, start_time=0.0)
    assert tb.allow(6, now=0.0) is False
    assert math.isinf(tb.retry_after(6, now=0.0))


def test_retry_after_zero_refill_rate():
    tb = TokenBucket(capacity=5, refill_rate=0.0, initial_tokens=2, start_time=0.0)
    assert tb.retry_after(2, now=0.0) == 0.0
    assert math.isinf(tb.retry_after(3, now=0.0))


def test_retry_after_exact_wait():
    tb = TokenBucket(capacity=10, refill_rate=2.0, initial_tokens=1, start_time=0.0)
    assert math.isclose(tb.retry_after(5, now=0.0), 2.0)


def test_zero_cost_allowed_without_deduction():
    tb = TokenBucket(capacity=5, refill_rate=1.0, initial_tokens=0, start_time=0.0)
    assert tb.allow(0, now=0.0) is True
    assert tb.tokens_available(0.0) == 0.0


def test_invalid_inputs_raise_value_error():
    with pytest.raises(ValueError):
        TokenBucket(capacity=0, refill_rate=1.0)
    with pytest.raises(ValueError):
        TokenBucket(capacity=5, refill_rate=-1.0)
    with pytest.raises(ValueError):
        TokenBucket(capacity=5, refill_rate=1.0, initial_tokens=6)
    tb = TokenBucket(capacity=5, refill_rate=1.0)
    with pytest.raises(ValueError):
        tb.allow(-1, now=0.0)
