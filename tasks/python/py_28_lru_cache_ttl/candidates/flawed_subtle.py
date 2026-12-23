from collections import OrderedDict
class TTLCache:
    def __init__(self, max_size: int, ttl: float) -> None:
        self.max_size = max_size
        self.ttl = ttl
        self._data: OrderedDict[str, tuple[object, float]] = OrderedDict()
    def put(self, key: str, value: object, now: float) -> None:
        if len(self._data) >= self.max_size and key not in self._data:
            self._data.popitem(last=False)
        self._data[key] = (value, now + self.ttl)  # BUG: no move_to_end on get & > instead of >=!
    def get(self, key: str, now: float) -> object | None:
        item = self._data.get(key)
        if not item:
            return None
        val, exp = item
        if now > exp:
            return None
        return val
