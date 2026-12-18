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
            raise ValueError("Invalid bucket parameters")
        tokens = capacity if initial_tokens is None else initial_tokens
        if not (0.0 <= tokens <= capacity):
            raise ValueError("initial_tokens out of range")
        self.capacity = float(capacity)
        self.refill_rate = float(refill_rate)
        self.tokens = float(tokens)
        self.watermark = float(start_time)

    def _projected(self, now: float) -> tuple[float, float]:
        delta = max(0.0, float(now) - self.watermark)
        new_tokens = min(self.capacity, self.tokens + delta * self.refill_rate)
        new_mark = max(self.watermark, float(now))
        return new_tokens, new_mark

    def tokens_available(self, now: float) -> float:
        return self._projected(now)[0]

    def allow(self, cost: float, now: float) -> bool:
        if cost < 0:
            raise ValueError("negative cost")
        new_tokens, new_mark = self._projected(now)
        self.tokens, self.watermark = new_tokens, new_mark
        if cost == 0:
            return True
        if cost > self.capacity or cost > self.tokens + 1e-12:
            return False
        self.tokens = max(0.0, self.tokens - cost)
        return True

    def retry_after(self, cost: float, now: float) -> float:
        if cost < 0:
            raise ValueError("negative cost")
        if cost > self.capacity:
            return math.inf
        avail = self.tokens_available(now)
        deficit = cost - avail
        if deficit <= 1e-12:
            return 0.0
        return math.inf if self.refill_rate == 0.0 else deficit / self.refill_rate
