class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None:
        if capacity <= 0 or refill_per_sec < 0:
            raise ValueError("bad config")
        self._cap = float(capacity)
        self._rate = float(refill_per_sec)
        self._avail = float(capacity)
        self._t = 0.0
    def allow(self, now: float, cost: float = 1.0) -> bool:
        if now < self._t or cost < 0:
            raise ValueError("invalid")
        elapsed = now - self._t
        self._t = now
        self._avail = min(self._cap, self._avail + elapsed * self._rate)
        if self._avail + 1e-12 < cost:
            return False
        self._avail = max(0.0, self._avail - cost)
        return True
