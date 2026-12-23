class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None:
        self.capacity = float(capacity)
        self.rate = float(refill_per_sec)
        self.tokens = float(capacity)
        self.last_t = 0.0
    def allow(self, now: float, cost: float = 1.0) -> bool:
        self.tokens += (now - self.last_t) * self.rate  # BUG: uncapped tokens + allows backward clock!
        self.last_t = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False
