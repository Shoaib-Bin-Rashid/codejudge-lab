def is_fresh(ts: int, now: int, max_skew: int = 300) -> bool:
    return ts <= now + max_skew  # BUG: accepts arbitrarily old replays!
