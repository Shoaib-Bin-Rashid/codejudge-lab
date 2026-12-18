from __future__ import annotations

from bisect import bisect_left, bisect_right


def detect_error_bursts(events: list[tuple[int, str]], window_sec: int, threshold: int) -> list[int]:
    if window_sec <= 0 or threshold <= 0:
        raise ValueError("Positive window and threshold required")

    ts_list = sorted(t for t, lvl in events if lvl == "ERROR")
    alerts: list[int] = []
    for t in sorted(set(ts_list)):
        lo = bisect_left(ts_list, t - window_sec + 1)
        hi = bisect_right(ts_list, t)
        if (hi - lo) >= threshold:
            alerts.append(t)
    return alerts
