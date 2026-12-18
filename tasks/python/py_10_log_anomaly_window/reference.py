from __future__ import annotations

from collections import deque


def detect_error_bursts(events: list[tuple[int, str]], window_sec: int, threshold: int) -> list[int]:
    if window_sec <= 0 or threshold <= 0:
        raise ValueError("window_sec and threshold must be > 0")

    err_ts = sorted(ts for ts, level in events if level == "ERROR")
    if not err_ts:
        return []

    win: deque[int] = deque()
    alerts: list[int] = []
    n = len(err_ts)
    i = 0

    while i < n:
        t = err_ts[i]
        while i < n and err_ts[i] == t:
            win.append(t)
            i += 1
        cutoff = t - window_sec + 1
        while win and win[0] < cutoff:
            win.popleft()
        if len(win) >= threshold:
            alerts.append(t)

    return alerts
