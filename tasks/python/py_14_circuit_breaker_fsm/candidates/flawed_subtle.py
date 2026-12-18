from __future__ import annotations


class CircuitBreaker:
    def __init__(self, failure_threshold: int, recovery_timeout: float) -> None:
        if failure_threshold < 1 or recovery_timeout <= 0:
            raise ValueError("invalid")
        self._threshold = failure_threshold
        self._timeout = float(recovery_timeout)
        self._state = "CLOSED"
        self._failures = 0
        self._opened_at: float | None = None

    def state(self, now: float) -> str:
        if self._state == "OPEN" and self._opened_at is not None and now >= self._opened_at + self._timeout:
            return "HALF_OPEN"
        return self._state

    def allow_request(self, now: float) -> bool:
        st = self.state(now)
        if st == "OPEN":
            return False
        # Subtle bug 1: in HALF_OPEN, allows unlimited concurrent probes (thundering herd)!
        if st == "HALF_OPEN":
            self._state = "HALF_OPEN"
        return True

    def record_success(self, now: float) -> None:
        # Subtle bug 2: forgets to reset _failures counter on success!
        self._state = "CLOSED"
        self._opened_at = None

    def record_failure(self, now: float) -> None:
        self._failures += 1
        if self._state == "HALF_OPEN" or self._failures >= self._threshold:
            self._state = "OPEN"
            self._opened_at = float(now)
