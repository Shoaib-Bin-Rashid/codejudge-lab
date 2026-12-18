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
        if capacity <= 0 or refill_rate < 0:
            raise ValueError("Invalid parameters")
        tokens = capacity if initial_tokens is None else initial_tokens
        if tokens < 0 or tokens > capacity:
            raise ValueError("Invalid initial_tokens")
        self._capacity = float(capacity)
        self._rate = float(refill_rate)
        self._tokens = float(tokens)
        self._last_time = float(start_time)

    def _refill(self, now: float) -> None:
        # Subtle bug 1: does not guard against backward clock skew (now < _last_time)
        elapsed = now - self._last_time
        self._tokens = min(self._capacity, self._tokens + elapsed * self._rate)
        self._last_time = now

    def tokens_available(self, now: float) -> float:
        elapsed = now - self._last_time
        return min(self._capacity, self._tokens + elapsed * self._rate)

    def allow(self, cost: float, now: float) -> bool:
        if cost < 0:
            raise ValueError("negative cost")
        self._refill(now)
        if self._tokens >= cost:
            self._tokens -= cost
            return True
        return False

    def retry_after(self, cost: float, now: float) -> float:
        if cost < 0:
            raise ValueError("negative cost")
        avail = self.tokens_available(now)
        if avail >= cost:
            return 0.0
        # Subtle bug 2: fails to return inf when cost > capacity (returns finite impossible wait)
        if self._rate == 0:
            return math.inf
        return (cost - avail) / self._rate
