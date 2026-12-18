from __future__ import annotations

import math


class TokenBucket:
    def __init__(
        self,
        capacity: float,
        refill_rate: float,
        initial_tokens: float | None = None,
        start_time: float = 0.0,
    ) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        if refill_rate < 0:
            raise ValueError("refill_rate must be >= 0")
        start_tokens = float(capacity) if initial_tokens is None else float(initial_tokens)
        if start_tokens < 0 or start_tokens > capacity:
            raise ValueError("initial_tokens must be in [0, capacity]")
        self._capacity = float(capacity)
        self._rate = float(refill_rate)
        self._tokens = start_tokens
        self._last_time = float(start_time)

    def _refill(self, now: float) -> None:
        if now <= self._last_time:
            return
        elapsed = now - self._last_time
        self._tokens = min(self._capacity, self._tokens + elapsed * self._rate)
        self._last_time = float(now)

    def tokens_available(self, now: float) -> float:
        if now <= self._last_time:
            return self._tokens
        return min(self._capacity, self._tokens + (now - self._last_time) * self._rate)

    def allow(self, cost: float, now: float) -> bool:
        if cost < 0:
            raise ValueError("cost must be >= 0")
        self._refill(now)
        if cost == 0:
            return True
        if cost > self._capacity or self._tokens + 1e-12 < cost:
            return False
        self._tokens = max(0.0, self._tokens - cost)
        return True

    def retry_after(self, cost: float, now: float) -> float:
        if cost < 0:
            raise ValueError("cost must be >= 0")
        if cost > self._capacity:
            return math.inf
        avail = self.tokens_available(now)
        if avail + 1e-12 >= cost:
            return 0.0
        if self._rate == 0.0:
            return math.inf
        return (cost - avail) / self._rate
