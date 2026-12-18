from __future__ import annotations

from enum import Enum


class _State(str, Enum):
    CLOSED = "CLOSED"
    OPEN = "OPEN"
    HALF_OPEN = "HALF_OPEN"


class CircuitBreaker:
    def __init__(self, failure_threshold: int, recovery_timeout: float) -> None:
        if failure_threshold < 1 or recovery_timeout <= 0:
            raise ValueError("Bad config")
        self.failure_threshold = failure_threshold
        self.recovery_timeout = float(recovery_timeout)
        self._st = _State.CLOSED
        self._consec_failures = 0
        self._open_until = 0.0
        self._half_open_busy = False

    def _sync(self, now: float) -> None:
        if self._st is _State.OPEN and now >= self._open_until:
            self._st = _State.HALF_OPEN
            self._half_open_busy = False

    def state(self, now: float) -> str:
        if self._st is _State.OPEN and now >= self._open_until:
            return _State.HALF_OPEN.value
        return self._st.value

    def allow_request(self, now: float) -> bool:
        self._sync(now)
        if self._st is _State.CLOSED:
            return True
        if self._st is _State.OPEN:
            return False
        if self._half_open_busy:
            return False
        self._half_open_busy = True
        return True

    def record_success(self, now: float) -> None:
        self._st = _State.CLOSED
        self._consec_failures = 0
        self._half_open_busy = False

    def record_failure(self, now: float) -> None:
        self._sync(now)
        if self._st is _State.HALF_OPEN:
            self._st = _State.OPEN
            self._open_until = float(now) + self.recovery_timeout
            self._half_open_busy = False
        elif self._st is _State.CLOSED:
            self._consec_failures += 1
            if self._consec_failures >= self.failure_threshold:
                self._st = _State.OPEN
                self._open_until = float(now) + self.recovery_timeout
