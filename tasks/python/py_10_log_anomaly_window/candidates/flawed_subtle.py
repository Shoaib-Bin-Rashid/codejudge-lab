from __future__ import annotations

from collections import deque


def detect_error_bursts(events: list[tuple[int, str]], window_sec: int, threshold: int) -> list[int]:
    # Subtle bugs:
    # 1. Assumes input events are already sorted -> breaks on out-of-order stream!
    # 2. Uses strict `t - window_sec` instead of inclusive `t - window_sec + 1` -> window is 1 second too wide!
    # 3. Appends duplicate timestamps when multiple errors occur at the same `t`.
    if window_sec <= 0 or threshold <= 0:
        raise ValueError("invalid")
    win = deque()
    alerts = []
    for t, lvl in events:
        if lvl != "ERROR":
            continue
        win.append(t)
        while win and win[0] < t - window_sec:
            win.popleft()
        if len(win) >= threshold:
            alerts.append(t)
    return alerts
