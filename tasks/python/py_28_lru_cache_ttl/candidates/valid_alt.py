class TTLCache:
    def __init__(self, max_size: int, ttl: float) -> None:
        if max_size <= 0 or ttl <= 0:
            raise ValueError("invalid")
        self.max_size = max_size
        self.ttl = ttl
        self._store: dict[str, tuple[object, float]] = {}
        self._order: list[str] = []
    def put(self, key: str, value: object, now: float) -> None:
        if key in self._store:
            self._order.remove(key)
        elif len(self._order) >= self.max_size:
            old = self._order.pop(0)
            self._store.pop(old, None)
        self._store[key] = (value, now + self.ttl)
        self._order.append(key)
    def get(self, key: str, now: float) -> object | None:
        if key not in self._store:
            return None
        val, exp = self._store[key]
        if now >= exp:
            self._store.pop(key)
            self._order.remove(key)
            return None
        self._order.remove(key)
        self._order.append(key)
        return val
