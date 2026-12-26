def allow_req(events: list[float], now: float, win: float, limit: int) -> bool:
    active = [t for t in events if now - t < win]
    events[:] = active
    events.append(now)
    return len(active) < limit
