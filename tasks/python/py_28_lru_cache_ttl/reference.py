from collections import OrderedDict
class TTLCache:
    def __init__(self, max_size: int, ttl: float) -> None:
        if max_size <= 0 or ttl <= 0:
            raise ValueError("invalid config")
        self.max_size = max_size
        self.ttl = ttl
        self._data: OrderedDict[str, tuple[object, float]] = OrderedDict()
    def put(self, key: str, value: object, now: float) -> None:
        if key in self._data:
            self._data.pop(key)
        elif len(self._data) >= self.max_size:
            self._data.popitem(last=False)
        self._data[key] = (value, now + self.ttl)
    def get(self, key: str, now: float) -> object | None:
        item = self._data.get(key)
        if item is None:
            return None
        val, exp = item
        if now >= exp:
            self._data.pop(key, None)
            return None
        self._data.move_to_end(key)
        return val
