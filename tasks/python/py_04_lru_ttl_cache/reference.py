from __future__ import annotations

from collections import OrderedDict


class LRUTTLCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._cap = capacity
        self._data: OrderedDict[str, tuple[object, float]] = OrderedDict()

    def _purge(self, now: float) -> None:
        expired = [k for k, (_, exp) in self._data.items() if now >= exp]
        for k in expired:
            del self._data[k]

    def put(self, key: str, value: object, ttl: float, now: float) -> None:
        if ttl <= 0:
            raise ValueError("ttl must be > 0")
        self._purge(now)
        if key in self._data:
            self._data.move_to_end(key)
        elif len(self._data) >= self._cap:
            self._data.popitem(last=False)
        self._data[key] = (value, now + ttl)

    def get(self, key: str, now: float) -> object | None:
        entry = self._data.get(key)
        if entry is None:
            return None
        val, exp = entry
        if now >= exp:
            del self._data[key]
            return None
        self._data.move_to_end(key)
        return val

    def peek(self, key: str, now: float) -> object | None:
        entry = self._data.get(key)
        if entry is None:
            return None
        val, exp = entry
        if now >= exp:
            del self._data[key]
            return None
        return val

    def size(self, now: float) -> int:
        self._purge(now)
        return len(self._data)
