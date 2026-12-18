from __future__ import annotations


class CircuitBreaker:
    def __init__(self, failure_threshold: int, recovery_timeout: float) -> None:
        if failure_threshold < 1 or recovery_timeout <= 0:
            raise ValueError("Invalid circuit breaker configuration")
        self._threshold = failure_threshold
        self._timeout = float(recovery_timeout)
        self._state = "CLOSED"
        self._failures = 0
        self._opened_at: float | None = None
        self._probe_in_flight = False

    def state(self, now: float) -> str:
        if self._state == "OPEN" and self._opened_at is not None and now >= self._opened_at + self._timeout:
            return "HALF_OPEN"
        return self._state

    def allow_request(self, now: float) -> bool:
        cur = self.state(now)
        if cur == "CLOSED":
            return True
        if cur == "OPEN":
            return False
        # HALF_OPEN: allow strictly one concurrent probe
        if self._state == "OPEN":
            self._state = "HALF_OPEN"
            self._probe_in_flight = True
            return True
        if not self._probe_in_flight:
            self._probe_in_flight = True
            return True
        return False

    def record_success(self, now: float) -> None:
        _ = now
        self._state = "CLOSED"
        self._failures = 0
        self._opened_at = None
        self._probe_in_flight = False

    def record_failure(self, now: float) -> None:
        cur = self.state(now)
        if cur == "HALF_OPEN":
            self._state = "OPEN"
            self._opened_at = float(now)
            self._probe_in_flight = False
            return
        if cur == "CLOSED":
            self._failures += 1
            if self._failures >= self._threshold:
                self._state = "OPEN"
                self._opened_at = float(now)
                self._probe_in_flight = False
