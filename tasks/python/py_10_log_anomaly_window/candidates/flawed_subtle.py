from __future__ import annotations

from collections import deque


def detect_error_bursts(events: list[tuple[int, str]], window_sec: int, threshold: int) -> list[int]:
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
