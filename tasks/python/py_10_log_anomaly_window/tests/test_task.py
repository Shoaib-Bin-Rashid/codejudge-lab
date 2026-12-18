import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
detect_error_bursts = mod.detect_error_bursts


def test_basic_ordered_burst():
    ev = [(1, "ERROR"), (2, "INFO"), (3, "ERROR"), (5, "ERROR")]
    assert detect_error_bursts(ev, window_sec=5, threshold=3) == [5]


def test_out_of_order_events_handled():
    ev = [(10, "ERROR"), (8, "ERROR"), (9, "ERROR"), (1, "INFO")]
    assert detect_error_bursts(ev, window_sec=3, threshold=3) == [10]


def test_inclusive_window_boundary_exact():
    # window_sec=5 ending at t=10 covers [6, 10]; event at t=5 MUST NOT count!
    ev = [(5, "ERROR"), (7, "ERROR"), (10, "ERROR")]
    assert detect_error_bursts(ev, window_sec=5, threshold=3) == []
    ev2 = [(6, "ERROR"), (7, "ERROR"), (10, "ERROR")]
    assert detect_error_bursts(ev2, window_sec=5, threshold=3) == [10]


def test_same_timestamp_burst_deduplicated():
    ev = [(42, "ERROR"), (42, "ERROR"), (42, "ERROR"), (42, "ERROR")]
    assert detect_error_bursts(ev, window_sec=1, threshold=3) == [42]


def test_case_sensitive_error_level():
    ev = [(1, "error"), (2, "Error"), (3, "ERROR")]
    assert detect_error_bursts(ev, window_sec=10, threshold=2) == []


def test_multiple_alert_timestamps_sorted():
    ev = [(1, "ERROR"), (2, "ERROR"), (3, "ERROR"), (4, "ERROR")]
    assert detect_error_bursts(ev, window_sec=2, threshold=2) == [2, 3, 4]


def test_empty_and_no_errors():
    assert detect_error_bursts([], window_sec=5, threshold=1) == []
    assert detect_error_bursts([(1, "INFO"), (2, "WARN")], window_sec=5, threshold=1) == []


def test_invalid_params_raise():
    with pytest.raises(ValueError):
        detect_error_bursts([], window_sec=0, threshold=1)
    with pytest.raises(ValueError):
        detect_error_bursts([], window_sec=5, threshold=0)
