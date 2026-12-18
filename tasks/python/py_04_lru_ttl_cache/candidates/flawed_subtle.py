from __future__ import annotations

from collections import OrderedDict


class LRUTTLCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._cap = capacity
        self._data: OrderedDict[str, tuple[object, float]] = OrderedDict()

    def put(self, key: str, value: object, ttl: float, now: float) -> None:
        if ttl <= 0:
            raise ValueError("ttl must be > 0")
        # Subtle bug 1: evicts LRU BEFORE purging expired entries, unnecessarily dropping a live key!
        if key in self._data:
            self._data.move_to_end(key)
        elif len(self._data) >= self._cap:
            self._data.popitem(last=False)
        self._data[key] = (value, now + ttl)

    def get(self, key: str, now: float) -> object | None:
        if key not in self._data:
            return None
        val, exp = self._data[key]
        if now >= exp:
            del self._data[key]
            return None
        self._data.move_to_end(key)
        return val

    def peek(self, key: str, now: float) -> object | None:
        # Subtle bug 2: delegates to get(), accidentally mutating LRU recency order!
        return self.get(key, now)

    def size(self, now: float) -> int:
        return sum(1 for _, exp in self._data.values() if now < exp)
