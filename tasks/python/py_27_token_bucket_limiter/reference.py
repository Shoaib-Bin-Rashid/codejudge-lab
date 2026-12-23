class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None:
        if capacity <= 0 or refill_per_sec < 0:
            raise ValueError("invalid params")
        self.capacity = float(capacity)
        self.rate = float(refill_per_sec)
        self.tokens = float(capacity)
        self.last_t = 0.0
    def allow(self, now: float, cost: float = 1.0) -> bool:
        if now < self.last_t or cost < 0:
            raise ValueError("non-monotonic or negative cost")
        self.tokens = min(self.capacity, self.tokens + (now - self.last_t) * self.rate)
        self.last_t = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False
